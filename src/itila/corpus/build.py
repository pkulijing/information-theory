"""编排：从 book.pdf 构建出 book/ 下的全部派生产物。

产物均可由 book.pdf 重新生成，故整个 book/ 走 gitignore。构建一次约十几秒，
主要花在为「无 ▷ 的习题」按需渲染所在页 —— 老鼠是矢量绘制，只能看像素。
已渲染的页在单次构建内缓存，同页多题不重复渲染。
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from itila.corpus.bbox import Word, join_superscript, parse_bbox_pages, words_of_page
from itila.corpus.chapters import Chapter, build_chapters
from itila.corpus.exercises import scan_exercises
from itila.corpus.markers import Recommend, classify, margin_rect_px
from itila.corpus.pages import MAX_CHAPTER, PageInfo, read_page, split_pages
from itila.corpus.pgm import Gray, ink_density, parse_pgm
from itila.corpus.poppler import pdftoppm_gray, pdftotext_bbox_layout, pdftotext_layout

_EXERCISE_NUMBER = re.compile(r"^(\d+)\.(\d+)\.$")

#: 渲染 DPI。墨密度阈值是在这个 DPI 下校准的，改动需重新校准（见 markers.py）。
RENDER_DPI = 150


@dataclass(frozen=True)
class Exercise:
    """习题索引的一条记录，直接序列化进 exercises.json。"""

    chapter: int
    number: int
    label: str
    difficulty: int | None
    difficulty_max: int | None
    needs_computer: bool
    solution_page: int | None
    recommend: str
    pdf_page: int
    book_page: int | None


@dataclass(frozen=True)
class Corpus:
    """一次构建的全部产物。"""

    chapters: list[Chapter]
    exercises: list[Exercise]
    pages: list[str]
    #: PDF 页 -> 书页 的精确映射。章首页不印页码，故 book_page 可为 None。
    page_map: list[dict]

    @property
    def unresolved(self) -> list[str]:
        """难度仍未补齐的题号。正常构建下应为空。"""
        return [e.label for e in self.exercises if e.difficulty is None]


def _anchors(words: list[Word]) -> dict[tuple[int, int], tuple[Word, Word]]:
    """页内 (章, 题) → (Exercise 词, 题号词)。用于回捞上标与定位边距带。"""
    found: dict[tuple[int, int], tuple[Word, Word]] = {}
    for i, w in enumerate(words):
        if w.text != "Exercise" or i + 1 >= len(words):
            continue
        m = _EXERCISE_NUMBER.match(words[i + 1].text)
        if m:
            found[(int(m.group(1)), int(m.group(2)))] = (w, words[i + 1])
    return found


def _book_page_of(page_infos: dict[int, PageInfo], pdf_page: int) -> int | None:
    info = page_infos.get(pdf_page)
    return info.book_page if info else None


def build_corpus(pdf: Path, dpi: int = RENDER_DPI) -> Corpus:
    """跑完整条流水线。需要 book.pdf 与 poppler 在位。"""
    pages = split_pages(pdftotext_layout(pdf))
    bbox_pages = parse_bbox_pages(pdftotext_bbox_layout(pdf))

    infos = [read_page(text, pdf_page=i) for i, text in enumerate(pages, 1)]
    chapters = build_chapters(infos, expect_chapters=MAX_CHAPTER)
    by_pdf_page = {info.pdf_page: info for info in infos if info is not None}

    rendered: dict[int, Gray] = {}
    exercises: list[Exercise] = []

    for pdf_page, text in enumerate(pages, 1):
        raw_items = scan_exercises(text, pdf_page)
        if not raw_items:
            continue

        words = words_of_page(bbox_pages[pdf_page - 1]) if pdf_page <= len(bbox_pages) else []
        anchors = _anchors(words)

        for raw in raw_items:
            anchor = anchors.get((raw.chapter, raw.number))

            # 难度上标常被 -layout 甩到别的输出行上，用坐标捞回来补齐。
            if raw.unresolved and anchor is not None:
                raw = raw.backfilled(join_superscript(words, anchor[1]))

            margin_ink = None
            if not raw.has_triangle and anchor is not None:
                if pdf_page not in rendered:
                    rendered[pdf_page] = parse_pgm(pdftoppm_gray(pdf, pdf_page, dpi))
                head = anchor[0]
                margin_ink = ink_density(
                    rendered[pdf_page],
                    *margin_rect_px(head.x0, head.y0, head.y1, dpi),
                )

            recommend = classify(has_triangle=raw.has_triangle, margin_ink=margin_ink)
            exercises.append(
                Exercise(
                    chapter=raw.chapter,
                    number=raw.number,
                    label=raw.label,
                    difficulty=raw.difficulty,
                    difficulty_max=raw.difficulty_max,
                    needs_computer=raw.needs_computer,
                    solution_page=raw.solution_page,
                    recommend=recommend.value,
                    pdf_page=pdf_page,
                    book_page=_book_page_of(by_pdf_page, pdf_page),
                )
            )

    page_map = [
        {"pdf_page": info.pdf_page, "book_page": info.book_page, "chapter": info.chapter}
        for info in infos
        if info is not None
    ]

    return Corpus(chapters=chapters, exercises=exercises, pages=pages, page_map=page_map)


def write_corpus(corpus: Corpus, out_dir: Path) -> None:
    """把产物落盘到 out_dir（约定为仓库根的 book/）。"""
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)

    for i, text in enumerate(corpus.pages, 1):
        (pages_dir / f"{i:04d}.txt").write_text(text, encoding="utf-8")

    (out_dir / "chapters.json").write_text(
        json.dumps([asdict(c) for c in corpus.chapters], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "exercises.json").write_text(
        json.dumps([asdict(e) for e in corpus.exercises], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "pages.json").write_text(
        json.dumps(corpus.page_map, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def main() -> None:
    """``uv run python -m itila.corpus.build``"""
    root = Path(__file__).resolve().parents[3]
    corpus = build_corpus(root / "book.pdf")
    write_corpus(corpus, root / "book")

    counts = {r.value: sum(e.recommend == r.value for e in corpus.exercises) for r in Recommend}
    print(f"章 {len(corpus.chapters)}，页 {len(corpus.pages)}，习题 {len(corpus.exercises)}")
    print(f"推荐等级 {counts}")
    print(f"需计算机 {sum(e.needs_computer for e in corpus.exercises)}")
    print(f"难度未解析 {corpus.unresolved or '无'}")


if __name__ == "__main__":
    main()
