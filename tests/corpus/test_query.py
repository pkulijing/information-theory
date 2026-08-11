"""产物查询 API。

用合成产物目录测，不依赖真实构建 —— 这一层的逻辑是「按页码取文件、按条件筛题」，
与 book.pdf 无关。

历史坑：曾用 ``pdf_start + (book_page - book_start)`` 推算页码，
但章首页不印页码、导致 pdf_start 与 book_start 天然错位，取到的是相邻页。
现在改为持久化一张精确映射表，不做任何推算。
"""

import json
from pathlib import Path

import pytest

from itila.corpus.query import CorpusNotBuilt, load

CHAPTERS = [
    {
        "number": 1,
        "title": "Introduction",
        "pdf_start": 15,
        "pdf_end": 33,
        "book_start": 4,
        "book_end": 21,
    },
    {
        "number": 2,
        "title": "Probability",
        "pdf_start": 34,
        "pdf_end": 58,
        "book_start": 22,
        "book_end": 46,
    },
]

# 章首页 15 无书页码；16 起为书页 4，偏移 12。
PAGE_MAP = [{"pdf_page": 15, "book_page": None, "chapter": 1}] + [
    {"pdf_page": p, "book_page": p - 12, "chapter": 1 if p <= 33 else 2} for p in range(16, 59)
]

EXERCISES = [
    {
        "chapter": 1,
        "number": 4,
        "label": "1.4",
        "difficulty": 1,
        "difficulty_max": None,
        "needs_computer": False,
        "solution_page": None,
        "recommend": "recommended",
        "pdf_page": 24,
        "book_page": 12,
    },
    {
        "chapter": 1,
        "number": 5,
        "label": "1.5",
        "difficulty": 1,
        "difficulty_max": None,
        "needs_computer": False,
        "solution_page": None,
        "recommend": "especially",
        "pdf_page": 25,
        "book_page": 13,
    },
    {
        "chapter": 1,
        "number": 9,
        "label": "1.9",
        "difficulty": 4,
        "difficulty_max": None,
        "needs_computer": True,
        "solution_page": 19,
        "recommend": "none",
        "pdf_page": 26,
        "book_page": 14,
    },
    {
        "chapter": 2,
        "number": 1,
        "label": "2.1",
        "difficulty": 2,
        "difficulty_max": None,
        "needs_computer": False,
        "solution_page": None,
        "recommend": "especially",
        "pdf_page": 40,
        "book_page": 28,
    },
]


@pytest.fixture
def corpus_dir(tmp_path: Path) -> Path:
    (tmp_path / "pages").mkdir()
    for entry in PAGE_MAP:
        p = entry["pdf_page"]
        (tmp_path / "pages" / f"{p:04d}.txt").write_text(f"PDF-{p}", encoding="utf-8")
    (tmp_path / "chapters.json").write_text(json.dumps(CHAPTERS), encoding="utf-8")
    (tmp_path / "exercises.json").write_text(json.dumps(EXERCISES), encoding="utf-8")
    (tmp_path / "pages.json").write_text(json.dumps(PAGE_MAP), encoding="utf-8")
    return tmp_path


class TestLoad:
    def test_产物缺失时抛异常(self, tmp_path: Path):
        with pytest.raises(CorpusNotBuilt):
            load(tmp_path)

    def test_加载成功(self, corpus_dir: Path):
        c = load(corpus_dir)
        assert len(c.chapters) == 2
        assert len(c.exercises) == 4


class TestPageText:
    def test_按书页码取到正确的页(self, corpus_dir: Path):
        """书页 13 必须映射到 PDF 25，而不是相邻的 24。"""
        assert load(corpus_dir).page_text(13) == "PDF-25"

    def test_章首页偏移不影响映射(self, corpus_dir: Path):
        assert load(corpus_dir).page_text(4) == "PDF-16"

    def test_跨章仍正确(self, corpus_dir: Path):
        assert load(corpus_dir).page_text(28) == "PDF-40"

    def test_不存在的书页抛异常(self, corpus_dir: Path):
        with pytest.raises(KeyError):
            load(corpus_dir).page_text(9999)


class TestChapter:
    def test_取章元信息(self, corpus_dir: Path):
        assert load(corpus_dir).chapter(2)["title"] == "Probability"

    def test_不存在的章抛异常(self, corpus_dir: Path):
        with pytest.raises(KeyError):
            load(corpus_dir).chapter(99)

    def test_章正文拼接全部页(self, corpus_dir: Path):
        text = load(corpus_dir).chapter_text(1)
        assert "PDF-15" in text and "PDF-33" in text
        assert "PDF-34" not in text


class TestExercisesOf:
    def test_按章筛(self, corpus_dir: Path):
        assert [e["label"] for e in load(corpus_dir).exercises_of(1)] == ["1.4", "1.5", "1.9"]

    def test_只要必做(self, corpus_dir: Path):
        got = load(corpus_dir).exercises_of(1, recommend="especially")
        assert [e["label"] for e in got] == ["1.5"]

    def test_只要需编程(self, corpus_dir: Path):
        got = load(corpus_dir).exercises_of(1, needs_computer=True)
        assert [e["label"] for e in got] == ["1.9"]

    def test_限难度(self, corpus_dir: Path):
        got = load(corpus_dir).exercises_of(1, max_difficulty=1)
        assert [e["label"] for e in got] == ["1.4", "1.5"]

    def test_条件可叠加(self, corpus_dir: Path):
        got = load(corpus_dir).exercises_of(1, needs_computer=True, max_difficulty=1)
        assert got == []

    def test_按题号排序(self, corpus_dir: Path):
        got = load(corpus_dir).exercises_of(1)
        assert [e["number"] for e in got] == sorted(e["number"] for e in got)
