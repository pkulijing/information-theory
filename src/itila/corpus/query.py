"""读取 book/ 下的构建产物。**后续每一轮学习都从这里取原文与题目。**

用法（仓库根执行）::

    uv run python -m itila.corpus.query chapter 8      # 第 8 章正文 + 页码区间
    uv run python -m itila.corpus.query exercises 8    # 第 8 章习题清单
    uv run python -m itila.corpus.query must 8         # 只列必做（老鼠）
    uv run python -m itila.corpus.query code 8         # 只列需计算机的题（第 5 步题源）
    uv run python -m itila.corpus.query page 13        # 按**书页码**取原文
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path


class CorpusNotBuilt(Exception):
    """产物不存在。先跑 ``uv run python -m itila.corpus.build``。"""


@dataclass(frozen=True)
class Corpus:
    root: Path
    chapters: list[dict]
    exercises: list[dict]
    #: PDF 页 -> 书页 的精确映射（构建时实测落盘，不做偏移推算）。
    page_map: list[dict]

    def chapter(self, number: int) -> dict:
        for c in self.chapters:
            if c["number"] == number:
                return c
        raise KeyError(f"没有第 {number} 章")

    def chapter_text(self, number: int) -> str:
        c = self.chapter(number)
        parts = []
        for pdf in range(c["pdf_start"], c["pdf_end"] + 1):
            f = self.root / "pages" / f"{pdf:04d}.txt"
            if f.exists():
                parts.append(f.read_text(encoding="utf-8"))
        return "\n".join(parts)

    def page_text(self, book_page: int) -> str:
        """按书页码取原文（引用时用的就是这个页码）。

        走构建时落盘的精确映射，**不做偏移推算** —— 章首页不印页码，
        用 ``pdf_start`` 与 ``book_start`` 相减必然错位，会取到相邻页。
        """
        pdf = self.pdf_page_of(book_page)
        f = self.root / "pages" / f"{pdf:04d}.txt"
        if not f.exists():
            raise KeyError(f"书页 {book_page}（PDF {pdf}）的正文未落盘")
        return f.read_text(encoding="utf-8")

    def pdf_page_of(self, book_page: int) -> int:
        for entry in self.page_map:
            if entry["book_page"] == book_page:
                return entry["pdf_page"]
        raise KeyError(f"书页 {book_page} 不在映射表内")

    def exercises_of(
        self,
        chapter: int,
        recommend: str | None = None,
        needs_computer: bool | None = None,
        max_difficulty: int | None = None,
    ) -> list[dict]:
        items = [e for e in self.exercises if e["chapter"] == chapter]
        if recommend is not None:
            items = [e for e in items if e["recommend"] == recommend]
        if needs_computer is not None:
            items = [e for e in items if e["needs_computer"] is needs_computer]
        if max_difficulty is not None:
            items = [e for e in items if (e["difficulty"] or 0) <= max_difficulty]
        return sorted(items, key=lambda e: e["number"])


def load(root: Path | None = None) -> Corpus:
    """加载产物。默认在仓库根的 book/ 下找。"""
    if root is None:
        root = Path(__file__).resolve().parents[3] / "book"
    chapters = root / "chapters.json"
    exercises = root / "exercises.json"
    page_map = root / "pages.json"
    if not all(f.exists() for f in (chapters, exercises, page_map)):
        raise CorpusNotBuilt(f"{root} 下没有构建产物，先跑 uv run python -m itila.corpus.build")
    return Corpus(
        root=root,
        chapters=json.loads(chapters.read_text(encoding="utf-8")),
        exercises=json.loads(exercises.read_text(encoding="utf-8")),
        page_map=json.loads(page_map.read_text(encoding="utf-8")),
    )


def _format_exercise(e: dict) -> str:
    diff = e["difficulty"] if e["difficulty"] is not None else "?"
    if e["difficulty_max"]:
        diff = f"{diff}-{e['difficulty_max']}"
    tags = []
    if e["recommend"] == "especially":
        tags.append("必做")
    elif e["recommend"] == "recommended":
        tags.append("推荐")
    if e["needs_computer"]:
        tags.append("需编程")
    if e["solution_page"]:
        tags.append(f"解答 p.{e['solution_page']}")
    return f"  Ex {e['label']:<8} [{diff}]  书页 {e['book_page']}  {' / '.join(tags)}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="itila.corpus.query", description="查询教材产物")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("chapter", "exercises", "must", "code"):
        sub.add_parser(name).add_argument("number", type=int)
    sub.add_parser("page").add_argument("number", type=int)

    args = parser.parse_args(argv)
    corpus = load()

    if args.cmd == "chapter":
        c = corpus.chapter(args.number)
        print(f"第 {c['number']} 章 {c['title']}")
        print(f"书页 {c['book_start']}-{c['book_end']}（PDF {c['pdf_start']}-{c['pdf_end']}）")
        print(corpus.chapter_text(args.number))
    elif args.cmd == "page":
        print(corpus.page_text(args.number))
    else:
        filters = {
            "exercises": {},
            "must": {"recommend": "especially"},
            "code": {"needs_computer": True},
        }[args.cmd]
        items = corpus.exercises_of(args.number, **filters)
        print(f"第 {args.number} 章，{len(items)} 题")
        for e in items:
            print(_format_exercise(e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
