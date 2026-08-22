"""CLI：把一章的学习记录编织成单页 HTML。

uv run python -m itila.view.build 1          # → build/view/ch1.html
uv run python -m itila.view.build 1 2        # 一次多章
uv run python -m itila.view.build --all

产物落在 `build/`，已由根 `.gitignore` 的 `build/` 一条排除 —— 视图可由 `docs/`
完全重生成，入 git 只会制造巨大且无法 review 的 diff。**真源永远是 `docs/` 下那
几份 markdown，这里生成的一切都是读完即弃的。**
"""

import argparse
import html
import re
import sys
from pathlib import Path

from itila.view.chapter import Chapter, ChapterNotFound, discover
from itila.view.markdown import MathError, render
from itila.view.outline import Heading, slugify
from itila.view.template import COLUMN_HUES, page

DOCS = Path(__file__).resolve().parents[3] / "docs"
OUT = Path(__file__).resolve().parents[3] / "build" / "view"

# docs/1-第1章-信息论导引 → 取「第1章-信息论导引」里的标题部分
_DIRNAME_RE = re.compile(r"^(\d+)-(.+)$")


def find_chapter_dir(n: int, docs: Path = DOCS) -> Path:
    matches = [d for d in sorted(docs.glob(f"{n}-*")) if d.is_dir()]
    if not matches:
        raise ChapterNotFound(f"docs/ 下没有第 {n} 轮的目录")
    return matches[0]


def _toc_html(col_id: str, headings) -> str:
    """只收 h2/h3 —— h4 及以下在 1800 行的文档里会把目录本身变成第二篇文章。"""
    items = []
    for h in headings:
        if h.level not in (2, 3):
            continue
        cls = "l3" if h.level == 3 else ""
        items.append(
            f'<a href="#{html.escape(h.anchor)}" data-anchor="{html.escape(h.anchor)}" '
            f'class="{cls}">{html.escape(h.text)}</a>'
        )
    return f'<nav class="toc" id="{col_id}">{"".join(items)}</nav>' if items else ""


def _tag_units(body_html: str, headings) -> str:
    """给带单元号的标题挂 data-unit，供跨栏联动定位。"""
    for h in headings:
        if not h.unit:
            continue
        needle = f'id="{h.anchor}"'
        body_html = body_html.replace(needle, f'{needle} data-unit="{h.unit}"', 1)
    return body_html


def build_chapter(ch: Chapter) -> tuple[str, list[MathError]]:
    errors: list[MathError] = []
    units: set[str] = set()
    columns, switches = [], []
    # 整页共享一份 anchor 去重表：所有栏的 HTML 最终拼进同一个 DOM，而目录跳转走
    # getElementById（只返回第一个匹配）。每份文件各自去重的话，两份记录里各有一
    # 个「小结」就会让拷问栏的目录静默跳到预览栏去。
    seen: dict[str, int] = {}

    for col in ch.columns:
        hue = COLUMN_HUES[col.key]
        toc_id = f"toc-{col.key}"
        if col.exists:
            r = render(col.text, seen)
            errors.extend(r.math_errors)
            units |= {h.unit for h in r.headings if h.unit}
            body = _tag_units(r.html, r.headings)
            toc = _toc_html(toc_id, r.headings)
            toc_btn = f'<button class="toc-btn" data-toc="{toc_id}">目录 ▾</button>' if toc else ""
            base = f"{len(col.text)} 字"
        else:
            body = (
                f'<div class="empty">『{html.escape(col.filename)}』尚未产出<br>'
                f"<small>六步流程走到这一步时会出现在这里</small></div>"
            )
            toc, toc_btn, base = "", "", "—"

        columns.append(
            f'<section class="col" data-key="{col.key}" data-has="{int(col.exists)}" style="--hue:{hue}">'
            f'<header class="col-head"><b>{html.escape(col.title)}</b>'
            f"<span>{html.escape(col.hint)}</span>{toc_btn}"
            f'<span class="n" data-base="{base}">{base}</span></header>'
            f"{toc}"
            f'<div class="body">{body}</div>'
            f"</section>"
        )
        dim = "" if col.exists else ' style="opacity:.45"'
        switches.append(
            f'<button class="chip colsw" data-key="{col.key}" aria-pressed="true"{dim}>'
            f"{html.escape(col.title)}</button>"
        )

    if ch.appendices:
        parts, heads = [], []
        for ap in ch.appendices:
            r = render(ap.text, seen)
            errors.extend(r.math_errors)
            anchor = slugify(f"附录-{ap.title}", seen)
            heads.append(Heading(2, ap.title, anchor, None))
            heads.extend(r.headings)
            parts.append(
                f'<h2 id="{html.escape(anchor)}" class="ap-sep">{html.escape(ap.filename)}</h2>{r.html}'
            )
        toc = _toc_html("toc-APPENDIX", heads)
        columns.append(
            f'<section class="col" data-key="APPENDIX" data-has="1" hidden style="--hue:'
            f'{COLUMN_HUES["APPENDIX"]}">'
            f'<header class="col-head"><b>附录</b><span>需求 / 计划 / 总结 / 笔记</span>'
            f'<button class="toc-btn" data-toc="toc-APPENDIX">目录 ▾</button>'
            f'<span class="n" data-base="{len(ch.appendices)} 份">{len(ch.appendices)} 份</span>'
            f"</header>{toc}"
            f'<div class="body">{"".join(parts)}</div></section>'
        )
        switches.append(
            '<button class="chip colsw" data-key="APPENDIX" aria-pressed="false">附录</button>'
        )

    unitbar = ""
    if units:
        btns = "".join(
            f'<button class="chip unit" data-unit="{u}" aria-pressed="false">{u}</button>'
            for u in sorted(units)
        )
        unitbar = f'<div id="units"><b>单元</b>{btns}</div>'

    subtitle = f"{sum(1 for c in ch.columns if c.exists)}/4 份主记录"
    title = ch.name.split("-", 1)[-1] if "-" in ch.name else ch.name

    return (
        page(
            title=html.escape(f"{title} · 学习记录"),
            heading=html.escape(title),
            subtitle=html.escape(subtitle),
            unitbar=unitbar,
            switches="".join(switches),
            columns="".join(columns),
        ),
        errors,
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="itila.view.build", description="生成一章学习记录的单页合并视图"
    )
    ap.add_argument("chapters", nargs="*", type=int, help="轮次编号，如 1")
    ap.add_argument("--all", action="store_true", help="所有含主记录的轮次")
    ap.add_argument("--docs", type=Path, default=DOCS)
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args(argv)

    nums = list(a.chapters)
    if a.all:
        nums = sorted(
            {
                int(m.group(1))
                for d in a.docs.iterdir()
                if d.is_dir() and (m := _DIRNAME_RE.match(d.name))
            }
        )
    if not nums:
        ap.error("给出轮次编号，或用 --all")

    a.out.mkdir(parents=True, exist_ok=True)

    ok = 0
    for n in nums:
        try:
            ch = discover(find_chapter_dir(n, a.docs))
        except ChapterNotFound as e:
            if not a.all:
                print(f"✗ 第 {n} 轮：{e}", file=sys.stderr)
            continue
        html_out, errors = build_chapter(ch)
        dest = a.out / f"ch{n}.html"
        dest.write_text(html_out, encoding="utf-8")
        note = f"  ⚠ {len(errors)} 条公式未能渲染" if errors else ""
        have = sum(1 for c in ch.columns if c.exists)
        print(f"✓ {dest}  ({have}/4 主记录, {len(html_out) // 1024} KB){note}")
        for e in errors[:5]:
            print(f"    {e.source[:60]!r} — {e.reason}", file=sys.stderr)
        ok += 1

    if not ok:
        print("没有生成任何视图", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
