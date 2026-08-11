"""习题行解析。

原书把难度、是否需计算机、解答页码合并写在题号后的一个上标括号里：

- ``[2 ]``        难度 2、无解答
- ``[2, p.17]``   难度 2、解答在书页 17
- ``[3C ]``       难度 3、**需要计算机**（全书 11 道）
- ``[3C, p.46]``  三者齐全
- ``[4-5 ]``      难度区间（全书仅 Ex 34.3 一处）

▷（Recommended）在文本层降级为题号前的一个孤立点。只有老鼠（Especially
recommended）是矢量绘制、文本层完全无痕，由 markers.py 经版面坐标 +
像素探测补齐。

**必须行首锚定**：正文里大量出现 "see Exercise 1.4"、"Solution to Exercise 1.6"，
不锚定会产出大批幽灵条目。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, replace

# 难度 / 需计算机 / 解答页三合一的上标括号。文本层与 bbox 回捞共用这一份。
_BRACKET_BODY = r"""
    \[
    (?P<difficulty>[1-5])
    (?:-(?P<difficulty_max>[1-5]))?  # 难度区间，如 [4-5]
    (?P<computer>C)?                 # 需要计算机
    (?:[ ]*,[ ]*p\.[ ]*(?P<solution>\d+))?
    [ ]*
    \]
"""

_BRACKET = re.compile(r"^\s*" + _BRACKET_BODY + r"\s*$", re.VERBOSE)

# 行首（可有一个孤立点表示 ▷）+ Exercise + 章.题 + 可选的难度/解答括号
_EXERCISE = re.compile(
    r"""^
    [ \t]*
    (?P<triangle>\.[ \t]+)?          # ▷ 降级成的孤立点
    Exercise[ ](?P<chapter>\d+)\.(?P<number>\d+)\.
    (?:"""
    + _BRACKET_BODY
    + r""")?
    (?=$|[ \t])                      # 括号后必须是行尾或空白，避免粘连误配
    """,
    re.VERBOSE,
)


@dataclass(frozen=True)
class Bracket:
    """上标括号的解析结果。"""

    difficulty: int
    difficulty_max: int | None
    needs_computer: bool
    solution_page: int | None


def parse_bracket(text: str) -> Bracket | None:
    """解析独立的上标括号字符串（如 bbox 回捞拼出的 ``[2, p.17]``）。"""
    m = _BRACKET.match(text)
    if not m:
        return None
    return Bracket(
        difficulty=int(m.group("difficulty")),
        difficulty_max=int(m["difficulty_max"]) if m["difficulty_max"] else None,
        needs_computer=m.group("computer") is not None,
        solution_page=int(m["solution"]) if m["solution"] else None,
    )


@dataclass(frozen=True)
class RawExercise:
    """从文本层能拿到的部分。推荐等级与是否需计算机由 markers.py 补齐。"""

    chapter: int
    number: int
    difficulty: int | None
    solution_page: int | None
    has_triangle: bool
    needs_computer: bool = False
    #: 难度写成区间时的上界（如 [4-5] 的 5）；单值时为 None。
    difficulty_max: int | None = None
    pdf_page: int | None = None

    @property
    def label(self) -> str:
        return f"{self.chapter}.{self.number}"

    @property
    def unresolved(self) -> bool:
        """难度上标被 -layout 打乱而丢失。实测约 20% 的题会命中，由 bbox 回捞补齐。"""
        return self.difficulty is None

    def backfilled(self, bracket_text: str) -> RawExercise:
        """用 bbox 回捞到的括号补齐缺失字段。

        **只补空缺、不覆盖** —— 文本层已经读到的值更可信，回捞是兜底而非重解。
        """
        if not self.unresolved:
            return self
        parsed = parse_bracket(bracket_text)
        if parsed is None:
            return self
        return replace(
            self,
            difficulty=parsed.difficulty,
            difficulty_max=parsed.difficulty_max,
            needs_computer=parsed.needs_computer,
            solution_page=parsed.solution_page,
        )


def parse_exercise_line(line: str, pdf_page: int | None = None) -> RawExercise | None:
    """解析单行。非习题起始行（含正文交叉引用）返回 None。"""
    m = _EXERCISE.match(line)
    if not m:
        return None

    solution = m.group("solution")
    difficulty = m.group("difficulty")
    difficulty_max = m.group("difficulty_max")

    return RawExercise(
        chapter=int(m.group("chapter")),
        number=int(m.group("number")),
        difficulty=int(difficulty) if difficulty else None,
        solution_page=int(solution) if solution else None,
        has_triangle=m.group("triangle") is not None,
        needs_computer=m.group("computer") is not None,
        difficulty_max=int(difficulty_max) if difficulty_max else None,
        pdf_page=pdf_page,
    )


def scan_exercises(page_text: str, pdf_page: int) -> list[RawExercise]:
    """扫一页里的全部习题，按出现顺序返回。"""
    found = []
    for line in page_text.splitlines():
        item = parse_exercise_line(line, pdf_page=pdf_page)
        if item is not None:
            found.append(item)
    return found
