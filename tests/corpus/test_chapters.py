"""由逐页 PageInfo 归并出各章的页码区间。"""

import pytest

from itila.corpus.chapters import Chapter, ChapterLayoutError, build_chapters
from itila.corpus.pages import PageInfo


def info(pdf: int, book: int | None, ch: int, title: str = "T") -> PageInfo:
    return PageInfo(pdf_page=pdf, book_page=book, chapter=ch, title=title)


class TestBuildChapters:
    def test_单章(self):
        chapters = build_chapters([info(20, None, 1, "Intro"), info(21, 9, 1), info(22, 10, 1)])
        assert chapters == [
            Chapter(number=1, title="Intro", pdf_start=20, pdf_end=22, book_start=9, book_end=10)
        ]

    def test_两章相邻不重叠(self):
        chapters = build_chapters(
            [
                info(20, None, 1, "Intro"),
                info(21, 9, 1),
                info(30, None, 2, "Probability"),
                info(31, 19, 2),
            ]
        )
        assert [c.number for c in chapters] == [1, 2]
        assert chapters[0].pdf_end < chapters[1].pdf_start

    def test_中间无页眉页被区间覆盖(self):
        """章内插图页没有跑页眉，但落在 [start, end] 内即视为属于该章。"""
        chapters = build_chapters([info(20, None, 1, "Intro"), info(25, 13, 1)])
        assert chapters[0].pdf_start == 20
        assert chapters[0].pdf_end == 25
        assert chapters[0].contains_pdf_page(23)

    def test_章标题取自章首页(self):
        """verso 页眉的标题与章首页一致，但章首页更权威（recto 给的是节标题）。"""
        chapters = build_chapters(
            [info(60, None, 3, "More about Inference"), info(61, 49, 3, "3.1: Some Section")]
        )
        assert chapters[0].title == "More about Inference"

    def test_无章首页时回退到页眉标题(self):
        chapters = build_chapters([info(61, 49, 3, "Fallback Title")])
        assert chapters[0].title == "Fallback Title"

    def test_按章号升序返回(self):
        chapters = build_chapters([info(30, 19, 2), info(20, 9, 1)])
        assert [c.number for c in chapters] == [1, 2]

    def test_忽略None项(self):
        chapters = build_chapters([info(20, None, 1, "Intro"), None, info(21, 9, 1)])
        assert len(chapters) == 1

    def test_空输入返回空(self):
        assert build_chapters([]) == []


class TestBookPageRange:
    def test_书页区间取自有页码的页(self):
        chapters = build_chapters([info(20, None, 1, "Intro"), info(21, 9, 1), info(25, 13, 1)])
        assert (chapters[0].book_start, chapters[0].book_end) == (9, 13)

    def test_整章无书页码时为None(self):
        chapters = build_chapters([info(20, None, 1, "Intro")])
        assert chapters[0].book_start is None


class TestValidation:
    def test_章区间重叠时抛异常(self):
        """两章页码交错说明解析错了，必须显式失败而不是静默产出错数据。"""
        with pytest.raises(ChapterLayoutError, match="重叠"):
            build_chapters([info(20, 9, 1), info(25, 14, 2), info(30, 19, 1)])

    def test_要求章号连续时缺章抛异常(self):
        with pytest.raises(ChapterLayoutError, match="缺少章"):
            build_chapters([info(20, 9, 1), info(30, 19, 3)], expect_chapters=3)

    def test_章号连续则通过(self):
        chapters = build_chapters(
            [info(20, 9, 1), info(30, 19, 2), info(40, 29, 3)], expect_chapters=3
        )
        assert len(chapters) == 3

    def test_默认不校验章号连续性(self):
        assert len(build_chapters([info(20, 9, 1), info(30, 19, 3)])) == 2


class TestContains:
    def test_边界为闭区间(self):
        c = Chapter(number=1, title="T", pdf_start=10, pdf_end=20, book_start=1, book_end=11)
        assert c.contains_pdf_page(10)
        assert c.contains_pdf_page(20)
        assert not c.contains_pdf_page(9)
        assert not c.contains_pdf_page(21)
