"""markdown → HTML 片段，行内与块级 LaTeX 就地转成 MathML。

**为什么在 Python 端转数学而不是丢给浏览器的 MathJax/KaTeX**：产物要能自包含
（发 Artifact 时 CSP 会 block 一切 CDN），也要能离线打开，还不该有「先看到源码
再跳成公式」的闪烁。MathML 由浏览器原生渲染，这三条同时满足，代价是依赖系统
数学字体（macOS 自带 STIX Two Math）。

**为什么必须用 dollarmath 而不是自己正则替换**：`$f^{|n|}(1-f)^{\\,7-|n|}$` 里的
`_` `*` 会被 markdown 的强调规则吃掉。dollarmath 在 tokenizer 层注册 inline rule，
天然优先于强调解析。
"""

from dataclasses import dataclass, field
from typing import Any

from latex2mathml.converter import convert as _tex_to_mathml
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin

from itila.view.outline import Heading, extract_unit, slugify


@dataclass
class MathError:
    """一条转换失败的公式。留着是为了让 build 能在收尾时报数 —— 静默降级会让
    公式悄悄变成等宽源码，而没人会去逐页核对 951 个公式。"""

    source: str
    reason: str


@dataclass
class RenderResult:
    html: str
    headings: list[Heading] = field(default_factory=list)
    math_errors: list[MathError] = field(default_factory=list)


def _make_md(errors: list[MathError]) -> MarkdownIt:
    """每次渲染新建实例：renderer 是捕获了本次 errors 的闭包，共享实例会串台。"""

    def render_math(content: str, opts: dict[str, Any]) -> str:
        display = "block" if opts["display_mode"] else "inline"
        try:
            out = _tex_to_mathml(content, display=display)
        except Exception as e:  # noqa: BLE001 —— 一条公式炸掉不该让整页渲染失败
            errors.append(MathError(content, f"{type(e).__name__}: {e}"))
            return _fallback(content)
        if "<merror" in out:
            errors.append(MathError(content, "latex2mathml 产出 merror"))
            return _fallback(content)
        return out

    return (
        MarkdownIt("commonmark", {"html": False, "linkify": False, "typographer": False})
        .enable("table")
        .enable("strikethrough")
        .use(dollarmath_plugin, renderer=render_math, double_inline=True)
    )


def _fallback(content: str) -> str:
    """转换失败时保留源码而非丢弃 —— 读者至少还能自己认公式。"""
    from markdown_it.common.utils import escapeHtml

    return f'<code class="math-error" title="LaTeX 未能渲染">{escapeHtml(content)}</code>'


def _inline_text(token: Any) -> str:
    """取 inline token 的纯文本，用于标题去格式化后做 anchor。"""
    if not token.children:
        return token.content
    keep = ("text", "code_inline", "math_inline", "math_inline_double")
    return "".join(c.content for c in token.children if c.type in keep)


def render(text: str, seen: dict[str, int] | None = None) -> RenderResult:
    """渲染一份 markdown，返回 HTML 片段、目录与失败公式清单。

    `seen` 必须由调用方跨文件共享：四个栏的 HTML 最终拼进同一个 DOM，而目录跳转
    走 `getElementById`，它只返回文档里第一个匹配。两份记录各有一个「小结」时，
    点拷问栏的「小结」会静默跳到预览栏去。去重范围必须是整页，不是单文件。
    """
    errors: list[MathError] = []
    md = _make_md(errors)
    tokens = md.parse(text)

    headings: list[Heading] = []
    seen = {} if seen is None else seen
    for i, tok in enumerate(tokens):
        if tok.type != "heading_open":
            continue
        raw = _inline_text(tokens[i + 1]) if i + 1 < len(tokens) else ""
        anchor = slugify(raw, seen)
        tok.attrSet("id", anchor)
        level = int(tok.tag[1:])
        headings.append(Heading(level, raw.strip(), anchor, extract_unit(raw)))

    html = md.renderer.render(tokens, md.options, {})
    return RenderResult(html=html, headings=headings, math_errors=errors)
