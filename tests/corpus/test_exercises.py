"""习题行解析：题号、难度、解答页码，以及 ▷ 的行首点信号。

难度与解答页合并写在一个上标括号里：`[2 ]`（无解答）/ `[2, p.17]`（有解答）。
实测全书 418 道题，其中 402 道的括号能从文本层拿到，约 4% 因上标定位被
`-layout` 打乱而丢失 —— 这类必须计入 unresolved，不许静默丢弃。
"""

from itila.corpus.exercises import (
    Bracket,
    RawExercise,
    parse_bracket,
    parse_exercise_line,
    scan_exercises,
)


class TestParseExerciseLine:
    def test_无解答(self):
        got = parse_exercise_line("            Exercise 1.5.[1 ] This exercise and the next")
        assert got == RawExercise(
            chapter=1, number=5, difficulty=1, solution_page=None, has_triangle=False
        )

    def test_有解答(self):
        got = parse_exercise_line("            Exercise 1.6.[2, p.17] (a) Calculate the")
        assert got is not None
        assert (got.difficulty, got.solution_page) == (2, 17)

    def test_解答页码无空格变体(self):
        got = parse_exercise_line("            Exercise 1.2.[2, p.16] Show that the error")
        assert got is not None
        assert got.solution_page == 16

    def test_带三角(self):
        got = parse_exercise_line("         . Exercise 1.8.[2 ] I asserted above that")
        assert got is not None
        assert got.has_triangle is True
        assert (got.chapter, got.number) == (1, 8)

    def test_不带三角(self):
        got = parse_exercise_line("            Exercise 1.5.[1 ] This exercise")
        assert got is not None
        assert got.has_triangle is False

    def test_上标丢失时难度为None(self):
        """Ex 1.4 实测就是这样：渲染页上有 [1]，文本层里没有。"""
        got = parse_exercise_line("         . Exercise 1.4.      Prove that this is so")
        assert got is not None
        assert got.difficulty is None
        assert got.solution_page is None
        assert got.has_triangle is True

    def test_两位数章号与题号(self):
        got = parse_exercise_line("            Exercise 33.12.[3, p.435] Consider the")
        assert got is not None
        assert (got.chapter, got.number) == (33, 12)
        assert got.solution_page == 435

    def test_难度5(self):
        got = parse_exercise_line("            Exercise 9.9.[5 ] Research project")
        assert got is not None
        assert got.difficulty == 5


class TestComputerMarker:
    """C（需计算机）写在难度括号内部，不在左边距 —— 实测 11 道题如此。

    这是第 5 步「实现」的现成题目清单：作者已经替我们标好了哪些该写成代码。
    """

    def test_C紧跟难度(self):
        got = parse_exercise_line("            Exercise 19.3.[3C ] Investigate how fast")
        assert got is not None
        assert (got.difficulty, got.needs_computer, got.solution_page) == (3, True, None)

    def test_C与解答页共存(self):
        got = parse_exercise_line("         . Exercise 2.39.[3C, p.46] The frequency pn of")
        assert got is not None
        assert (got.difficulty, got.needs_computer, got.solution_page) == (3, True, 46)
        assert got.has_triangle is True

    def test_无C时为False(self):
        got = parse_exercise_line("            Exercise 1.5.[1 ] This exercise")
        assert got is not None
        assert got.needs_computer is False

    def test_难度4带C(self):
        got = parse_exercise_line("            Exercise 42.8.[4C ] Implement this learning rule")
        assert got is not None
        assert (got.difficulty, got.needs_computer) == (4, True)


class TestDifficultyRange:
    """全书仅 Ex 34.3 一处写成区间 [4-5]，但不能因此丢掉信息。"""

    def test_区间取下界并保留上界(self):
        got = parse_exercise_line("            Exercise 34.3.[4-5 ] Create algorithms")
        assert got is not None
        assert (got.difficulty, got.difficulty_max) == (4, 5)

    def test_单值时上界为None(self):
        got = parse_exercise_line("            Exercise 1.5.[1 ] This exercise")
        assert got is not None
        assert got.difficulty_max is None


class TestNoFalsePositives:
    def test_正文交叉引用不命中(self):
        """必须行首锚定，否则正文里的 'see Exercise 1.4' 会产出幽灵条目。"""
        assert parse_exercise_line("    as shown in Exercise 1.4, we have the result") is None

    def test_句中引用不命中(self):
        assert parse_exercise_line("    This generalizes Exercise 2.16.[2 ] above") is None

    def test_solution段标题不命中(self):
        assert parse_exercise_line("    Solution to Exercise 1.6 (p.13).") is None

    def test_空行不命中(self):
        assert parse_exercise_line("") is None

    def test_无题号不命中(self):
        assert parse_exercise_line("            Exercise A.1.[2 ] foo") is None

    def test_行首点必须是孤立的(self):
        """省略号或小数点开头不算 ▷。"""
        assert parse_exercise_line("      ... Exercise 1.8.[2 ] foo") is None


class TestSubPartDifficulty:
    def test_子题独立难度不新建条目(self):
        """Ex 1.6(b) 自带 [3]，属于父题的一部分。"""
        assert parse_exercise_line("                (b) [3] Show that to leading order") is None


class TestParseBracket:
    """括号解析被文本层与 bbox 回捞两条路径共用，必须对同一形态给同一结果。"""

    def test_无解答(self):
        assert parse_bracket("[2 ]") == Bracket(2, None, False, None)

    def test_有解答(self):
        assert parse_bracket("[2, p.17]") == Bracket(2, None, False, 17)

    def test_需计算机(self):
        assert parse_bracket("[3C ]") == Bracket(3, None, True, None)

    def test_需计算机且有解答(self):
        assert parse_bracket("[3C, p.46]") == Bracket(3, None, True, 46)

    def test_难度区间(self):
        assert parse_bracket("[4-5 ]") == Bracket(4, 5, False, None)

    def test_无空格变体(self):
        assert parse_bracket("[2]") == Bracket(2, None, False, None)

    def test_空串返回None(self):
        assert parse_bracket("") is None

    def test_非括号返回None(self):
        assert parse_bracket("Prove that this") is None

    def test_难度越界返回None(self):
        assert parse_bracket("[9 ]") is None


class TestBackfill:
    def test_用回捞的括号补齐难度(self):
        raw = parse_exercise_line("         . Exercise 1.4.      Prove that this is so")
        assert raw is not None and raw.unresolved
        filled = raw.backfilled("[1 ]")
        assert filled.difficulty == 1
        assert filled.unresolved is False
        # 其余字段原样保留
        assert (filled.chapter, filled.number, filled.has_triangle) == (1, 4, True)

    def test_回捞为空时保持unresolved(self):
        raw = parse_exercise_line("         . Exercise 1.4.      Prove that")
        assert raw is not None
        assert raw.backfilled("").unresolved is True

    def test_已有难度时不被覆盖(self):
        """文本层已拿到的值更可信，回捞只补空缺。"""
        raw = parse_exercise_line("            Exercise 1.5.[1 ] This exercise")
        assert raw is not None
        assert raw.backfilled("[4 ]").difficulty == 1


class TestScanExercises:
    def test_扫一页多题(self):
        page = "\n".join(
            [
                "            Exercise 1.5.[1 ] This exercise",
                "                code. Decode the received strings:",
                "            Exercise 1.6.[2, p.17] (a) Calculate",
                "         . Exercise 1.8.[2 ] I asserted above",
            ]
        )
        got = scan_exercises(page, pdf_page=25)
        assert [(e.chapter, e.number) for e in got] == [(1, 5), (1, 6), (1, 8)]
        assert [e.has_triangle for e in got] == [False, False, True]

    def test_记录所在页(self):
        got = scan_exercises("            Exercise 2.2.[1, p.40] Are the", pdf_page=42)
        assert got[0].pdf_page == 42

    def test_无题页返回空(self):
        assert scan_exercises("    just body text\n    more text", pdf_page=5) == []

    def test_unresolved可被识别(self):
        got = scan_exercises("         . Exercise 1.4.      Prove that", pdf_page=24)
        assert got[0].difficulty is None
