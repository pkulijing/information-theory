"""对真实 book.pdf 跑一次完整构建的端到端回归。

**这是全仓库唯一允许 skip 的测试**：`book.pdf` 不在 git 里（11MB 二进制），
他人 clone 后与 CI 上都没有，属 Constitution 明列的「跑测试的前提在这台机器上
根本不存在」。其余所有测试都以纯函数 + 合成 fixture 的形态覆盖，不受环境影响。

锚点选在书页 13：那一页同时并存三只老鼠与一个 ▷，是最强的回归靶子 —— 两类标记
走的是完全不同的解析路径（像素 vs 文本层），一页就能同时护住两条。
这些数字若变了，说明解析退化了。
"""

from __future__ import annotations

from pathlib import Path

import pytest

from itila.corpus.build import build_corpus
from itila.corpus.pages import MAX_CHAPTER

BOOK = Path(__file__).resolve().parents[2] / "book.pdf"

pytestmark = pytest.mark.skipif(
    not BOOK.exists(),
    reason="需要 book.pdf（不入 git，见 README「教材获取」）",
)

#: 全书实证基线。
TOTAL_EXERCISES = 418
TOTAL_RECOMMENDED = 208


@pytest.fixture(scope="module")
def corpus():
    return build_corpus(BOOK)


class TestChapters:
    def test_恰好50章(self, corpus):
        assert len(corpus.chapters) == MAX_CHAPTER

    def test_章号连续无缺(self, corpus):
        assert [c.number for c in corpus.chapters] == list(range(1, MAX_CHAPTER + 1))

    def test_区间互不重叠(self, corpus):
        for prev, cur in zip(corpus.chapters, corpus.chapters[1:], strict=False):
            assert prev.pdf_end < cur.pdf_start

    def test_章标题正确(self, corpus):
        titles = {c.number: c.title for c in corpus.chapters}
        assert titles[1] == "Introduction to Information Theory"
        assert titles[8] == "Dependent Random Variables"
        assert titles[16] == "Message Passing"
        assert titles[33] == "Variational Methods"

    def test_第1章覆盖书页12和13(self, corpus):
        ch1 = corpus.chapters[0]
        assert ch1.book_start is not None and ch1.book_end is not None
        assert ch1.book_start <= 12 <= ch1.book_end
        assert ch1.book_start <= 13 <= ch1.book_end


class TestExerciseCounts:
    def test_习题总数(self, corpus):
        assert len(corpus.exercises) == TOTAL_EXERCISES

    def test_题号无重复(self, corpus):
        labels = [e.label for e in corpus.exercises]
        assert len(set(labels)) == len(labels)

    def test_推荐等级三分且总和相等(self, corpus):
        counts = {"especially": 0, "recommended": 0, "none": 0}
        for e in corpus.exercises:
            counts[e.recommend] += 1
        assert counts["recommended"] == TOTAL_RECOMMENDED
        assert sum(counts.values()) == TOTAL_EXERCISES
        assert counts["especially"] > 0

    def test_难度全部解析成功(self, corpus):
        """bbox 回捞应把文本层丢失的 84 道全部补齐，不留缺口。"""
        assert corpus.unresolved == []

    def test_难度取值合法(self, corpus):
        for e in corpus.exercises:
            assert e.difficulty in (1, 2, 3, 4, 5)

    def test_存在需计算机的题(self, corpus):
        """这是第 5 步「实现」的题源，为空说明 C 标记解析坏了。"""
        assert sum(e.needs_computer for e in corpus.exercises) > 0


class TestAnchorRegression:
    """p.25（书页 13）同页并存三只老鼠与一个 ▷，是最强的回归锚点。"""

    def _find(self, corpus, label: str):
        return next(e for e in corpus.exercises if e.label == label)

    @pytest.mark.parametrize("label", ["1.5", "1.6", "1.7"])
    def test_老鼠题判为especially(self, corpus, label):
        assert self._find(corpus, label).recommend == "especially"

    @pytest.mark.parametrize("label", ["1.4", "1.8"])
    def test_三角题判为recommended(self, corpus, label):
        assert self._find(corpus, label).recommend == "recommended"

    def test_同页四题都在书页13(self, corpus):
        for label in ("1.5", "1.6", "1.7", "1.8"):
            assert self._find(corpus, label).book_page == 13

    def test_Ex1_4的难度靠回捞补齐(self, corpus):
        """它在扁平文本里没有难度括号，只有 bbox 能拿到。"""
        assert self._find(corpus, "1.4").difficulty == 1

    def test_解答页码正确(self, corpus):
        assert self._find(corpus, "1.6").solution_page == 17
        assert self._find(corpus, "1.7").solution_page == 19

    def test_C标记题被识别(self, corpus):
        ex = self._find(corpus, "2.39")
        assert ex.needs_computer is True
        assert ex.difficulty == 3
        assert ex.solution_page == 46


class TestPageMap:
    def test_覆盖全部被识别页(self, corpus):
        assert len(corpus.page_map) > 500

    def test_书页码偏移恒定为12(self, corpus):
        """实测正文部分 PDF 页 = 书页 + 12，无一例外。若变了说明页眉解析漂了。"""
        offsets = {
            e["pdf_page"] - e["book_page"] for e in corpus.page_map if e["book_page"] is not None
        }
        assert offsets == {12}

    def test_每章恰有一个章首页(self, corpus):
        openings = [e for e in corpus.page_map if e["book_page"] is None]
        assert len(openings) == MAX_CHAPTER
