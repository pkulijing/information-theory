"""一章的文件发现与分类 —— 本模块与 build.py 是仅有的两处碰磁盘的地方。

分栏顺序写死成六步流程的时间顺序（预览 → 复述 → 拷问 → 习题），而不是字母序：
读者的对照动作总是「我当时怎么答的」对「预览问了什么」对「拷问怎么判的」。
"""

from dataclasses import dataclass, field
from pathlib import Path

# 主栏 = 六步流程里人类与 AI 交替产出的四份核心记录，按时间顺序。
COLUMN_ORDER = ("PREVIEW", "RESTATE", "INTERROGATION", "EXERCISES")

COLUMN_TITLES = {
    "PREVIEW": "预览",
    "RESTATE": "闭卷复述",
    "INTERROGATION": "拷问",
    "EXERCISES": "习题",
}

COLUMN_HINTS = {
    "PREVIEW": "第 0 步 · AI 写 · 快照",
    "RESTATE": "第 2 步 · 人类手写 · 快照",
    "INTERROGATION": "第 3 步 · AI 写 · 可修订",
    "EXERCISES": "第 4 步 · 人类写 · 可修订",
}

# 附录：不进主栏，但同章可查。顺序即展示顺序。
APPENDIX_ORDER = ("PROMPT.md", "PLAN.md", "SUMMARY.md", "REVIEW.md")


class ChapterNotFound(Exception):
    """目录不存在，或目录里一份主记录都没有。"""


@dataclass
class Column:
    key: str
    title: str
    hint: str
    filename: str
    text: str
    exists: bool


@dataclass
class Appendix:
    filename: str
    title: str
    text: str


@dataclass
class Chapter:
    path: Path
    name: str
    columns: list[Column] = field(default_factory=list)
    appendices: list[Appendix] = field(default_factory=list)


def discover(path: Path) -> Chapter:
    """扫描一章的目录。

    缺文件**不是错误** —— 第 2 章进行中时 `RESTATE.md` 本就还没写，视图要能显示
    一个「尚未产出」的空栏，而不是拒绝生成。
    """
    if not path.is_dir():
        raise ChapterNotFound(f"章目录不存在：{path}")

    columns = []
    for key in COLUMN_ORDER:
        f = path / f"{key}.md"
        exists = f.is_file()
        columns.append(
            Column(
                key=key,
                title=COLUMN_TITLES[key],
                hint=COLUMN_HINTS[key],
                filename=f.name,
                text=f.read_text(encoding="utf-8") if exists else "",
                exists=exists,
            )
        )

    if not any(c.exists for c in columns):
        raise ChapterNotFound(f"{path} 下没有任何主记录（{'/'.join(COLUMN_ORDER)}）")

    appendices = []
    for name in APPENDIX_ORDER:
        f = path / name
        if f.is_file():
            appendices.append(
                Appendix(name, name.removesuffix(".md"), f.read_text(encoding="utf-8"))
            )
    for f in sorted(path.glob("NOTES-*.md")):
        appendices.append(
            Appendix(f.name, f.stem.removeprefix("NOTES-"), f.read_text(encoding="utf-8"))
        )

    return Chapter(path=path, name=path.name, columns=columns, appendices=appendices)
