"""跑页眉解析：把 PDF 物理页号映射到书页码与章号。

比「找 Chapter N 字样」稳得多 —— 正文里的交叉引用会让后者大量误命中，
而跑页眉是版式产物、格式固定。实测 641 页中 513 页有跑页眉，50 章全部命中；
缺页眉的是章首页、Part 分隔页与前后页（正常版式），由 chapters.py 插值补齐。

三种形态（每页顶部两行是免费下载版的版权水印，页眉在其后）：

- verso：``12 ⋯⋯ 1 — Introduction to Information Theory``
- recto：``1.2: Error-correcting codes ⋯⋯ 13``
- 章首页：孤立章号一行，下一行是章标题（无书页码）
"""

from __future__ import annotations

import re
from dataclasses import dataclass

#: 全书章数。用于拒绝把无关的孤立数字当成章首页。
MAX_CHAPTER = 50

#: 页眉候选行的扫描深度（跳过版权水印后再看几行）。
_HEADER_SCAN_LINES = 4

# 书页码 ⋯空白⋯ 章号 — 章标题
_VERSO = re.compile(r"^\s*(\d+)\s{2,}(\d+)\s+—\s+(\S.*?)\s*$")
# 节号: 节标题 ⋯空白⋯ 书页码
_RECTO = re.compile(r"^\s*(\d+)\.(\d+):\s+(\S.*?)\s{2,}(\d+)\s*$")
# 孤立章号
_LONE_NUMBER = re.compile(r"^\s*(\d+)\s*$")


@dataclass(frozen=True)
class PageInfo:
    """一页的定位信息。`book_page` 在章首页上为 None（该页不印页码）。"""

    pdf_page: int
    book_page: int | None
    chapter: int
    title: str


def split_pages(full_text: str) -> list[str]:
    """按换页符切分 pdftotext 的整本输出。末尾换页符不产生空页。"""
    pages = full_text.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    return pages


def parse_verso_header(line: str) -> tuple[int, int, str] | None:
    """解析 verso 页眉，返回 (书页码, 章号, 章标题)。"""
    m = _VERSO.match(line)
    if not m:
        return None
    chapter = int(m.group(2))
    if not 1 <= chapter <= MAX_CHAPTER:
        return None
    return int(m.group(1)), chapter, m.group(3)


def parse_recto_header(line: str) -> tuple[int, int, str] | None:
    """解析 recto 页眉，返回 (书页码, 章号, 节标题)。"""
    m = _RECTO.match(line)
    if not m:
        return None
    chapter = int(m.group(1))
    if not 1 <= chapter <= MAX_CHAPTER:
        return None
    return int(m.group(4)), chapter, m.group(3)


def parse_chapter_opening(lines: list[str]) -> tuple[int, str] | None:
    """章首页：孤立章号一行 + 紧随的章标题行。返回 (章号, 章标题)。"""
    if len(lines) < 2:
        return None
    m = _LONE_NUMBER.match(lines[0])
    if not m:
        return None
    chapter = int(m.group(1))
    if not 1 <= chapter <= MAX_CHAPTER:
        return None
    title = lines[1].strip()
    if not title:
        return None
    return chapter, title


def _content_lines(page_text: str) -> list[str]:
    """跳过每页顶部的版权水印，返回其后的非空行。

    水印是免费下载版每页都有的两行，不跳过会让页眉扫描全部落空。
    """
    lines = [ln for ln in page_text.splitlines() if ln.strip()]
    while lines and (
        lines[0].lstrip().startswith("Copyright Cambridge University Press")
        or lines[0].lstrip().startswith("You can buy this book")
    ):
        lines.pop(0)
    return lines


def read_page(page_text: str, pdf_page: int) -> PageInfo | None:
    """从一页文本里读出定位信息；该页无任何页眉信号时返回 None。"""
    lines = _content_lines(page_text)

    for line in lines[:_HEADER_SCAN_LINES]:
        verso = parse_verso_header(line)
        if verso:
            book_page, chapter, title = verso
            return PageInfo(pdf_page, book_page, chapter, title)

        recto = parse_recto_header(line)
        if recto:
            book_page, chapter, title = recto
            return PageInfo(pdf_page, book_page, chapter, title)

    opening = parse_chapter_opening(lines[:2])
    if opening:
        chapter, title = opening
        return PageInfo(pdf_page, None, chapter, title)

    return None
