"""把逐页的 PageInfo 归并成各章的页码区间。

章的范围取「该章所有被识别页的最小/最大 PDF 页号」，而不是「下一章起点减一」——
后者会把章之间的 Part 分隔页错并进上一章。区间内无页眉的页（插图页等）
由区间自然覆盖。
"""

from __future__ import annotations

from dataclasses import dataclass

from itila.corpus.pages import PageInfo


class ChapterLayoutError(Exception):
    """章节版面不自洽。宁可显式失败，也不产出错误的页码映射。"""


@dataclass(frozen=True)
class Chapter:
    number: int
    title: str
    pdf_start: int
    pdf_end: int
    book_start: int | None
    book_end: int | None

    def contains_pdf_page(self, pdf_page: int) -> bool:
        return self.pdf_start <= pdf_page <= self.pdf_end


def build_chapters(
    infos: list[PageInfo | None],
    expect_chapters: int | None = None,
) -> list[Chapter]:
    """归并出各章区间。

    `expect_chapters` 非空时额外校验章号 1..N 无缺失 —— 构建全书时应当传，
    这样解析退化会当场炸掉，而不是悄悄少几章。
    """
    grouped: dict[int, list[PageInfo]] = {}
    for info in infos:
        if info is not None:
            grouped.setdefault(info.chapter, []).append(info)

    chapters = [_make_chapter(num, pages) for num, pages in sorted(grouped.items())]

    _assert_no_overlap(chapters)
    if expect_chapters is not None:
        _assert_complete(chapters, expect_chapters)

    return chapters


def _make_chapter(number: int, pages: list[PageInfo]) -> Chapter:
    book_pages = [p.book_page for p in pages if p.book_page is not None]

    # 章首页（无书页码）给的是章标题，比 recto 页眉的节标题更权威。
    openings = [p for p in pages if p.book_page is None]
    title = openings[0].title if openings else pages[0].title

    return Chapter(
        number=number,
        title=title,
        pdf_start=min(p.pdf_page for p in pages),
        pdf_end=max(p.pdf_page for p in pages),
        book_start=min(book_pages) if book_pages else None,
        book_end=max(book_pages) if book_pages else None,
    )


def _assert_no_overlap(chapters: list[Chapter]) -> None:
    for prev, cur in zip(chapters, chapters[1:], strict=False):
        if cur.pdf_start <= prev.pdf_end:
            raise ChapterLayoutError(
                f"第 {prev.number} 章 (p{prev.pdf_start}-{prev.pdf_end}) 与"
                f"第 {cur.number} 章 (p{cur.pdf_start}-{cur.pdf_end}) 页码区间重叠"
            )


def _assert_complete(chapters: list[Chapter], expected: int) -> None:
    found = {c.number for c in chapters}
    missing = [n for n in range(1, expected + 1) if n not in found]
    if missing:
        raise ChapterLayoutError(f"缺少章：{missing}")
