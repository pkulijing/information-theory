"""系综与熵：$h(x)$、$H(X)$、可分解性、相对熵。

期望值分两类来源，测试里逐条注明：**书上印出来的数**（表 2.9、Example 2.12/2.13、
式 2.40-2.42）与**人类做题算出来的数**（Ex 2.21、2.22、2.39）。两类都不许从
解答页现抄 —— 前者是正文，后者是人先算完才填进来的。
"""

import math

import pytest

from itila.entropy.ensemble import Ensemble

#: 表 2.9（书页 32）：英文文本里 27 个字符的出现概率。
#:
#: **这张表加起来是 1.0002 而不是 1** —— 原书按四位小数印，四舍五入的残差没有回填。
#: 所以拿它建系综必须放宽归一容差，见 TestTable29.test_原书的表并不精确归一。
TABLE_2_9 = {
    "a": 0.0575,
    "b": 0.0128,
    "c": 0.0263,
    "d": 0.0285,
    "e": 0.0913,
    "f": 0.0173,
    "g": 0.0133,
    "h": 0.0313,
    "i": 0.0599,
    "j": 0.0006,
    "k": 0.0084,
    "l": 0.0335,
    "m": 0.0235,
    "n": 0.0596,
    "o": 0.0689,
    "p": 0.0192,
    "q": 0.0008,
    "r": 0.0508,
    "s": 0.0567,
    "t": 0.0706,
    "u": 0.0334,
    "v": 0.0069,
    "w": 0.0119,
    "x": 0.0073,
    "y": 0.0164,
    "z": 0.0007,
    "-": 0.1928,
}


def english() -> Ensemble:
    return Ensemble(list(TABLE_2_9), list(TABLE_2_9.values()), tol=1e-3)


class TestTable29:
    """T1 / T2：表 2.9 与 Example 2.12，期望值全是书页 32 直接印出来的。"""

    def test_原书的表并不精确归一(self):
        assert sum(TABLE_2_9.values()) == pytest.approx(1.0002, abs=1e-9)

    def test_单个结果的信息量(self):
        """书页 32 正文：z 是 10.4 bits、e 是 3.5 bits。"""
        e = english()
        assert e.shannon_information_content("z") == pytest.approx(10.4, abs=0.1)
        assert e.shannon_information_content("e") == pytest.approx(3.5, abs=0.1)

    def test_表里第四列的其余几个(self):
        e = english()
        for outcome, printed in (("j", 10.7), ("q", 10.3), ("-", 2.4), ("a", 4.1)):
            assert e.shannon_information_content(outcome) == pytest.approx(printed, abs=0.1)

    def test_整表的熵约为4_11(self):
        """Example 2.12（书页 32）："about 4.11 bits"。"""
        assert english().entropy() == pytest.approx(4.11, abs=0.01)

    def test_熵就是信息量的期望(self):
        """$H$ 是 $h$ 的期望（式 2.34 → 2.35），这是两者关系的可执行形式。"""
        e = english()
        assert e.entropy() == pytest.approx(e.expectation(e.shannon_information_content))


class TestUniformBound:
    """T3：式 (2.36)，$H(X)\\le\\log|\\mathcal{A}_X|$，取等**当且仅当**均匀。"""

    @pytest.mark.parametrize("n", [1, 2, 3, 5, 27])
    def test_均匀分布的熵取到上界(self, n):
        assert Ensemble.uniform(range(n)).entropy() == pytest.approx(math.log2(n))

    def test_非均匀严格小于上界(self):
        skewed = Ensemble(["a", "b", "c"], [0.5, 0.3, 0.2])
        assert skewed.entropy() < math.log2(3)

    def test_冗余度在均匀时为零(self):
        """式 (2.37)：$1-H/\\log|\\mathcal{A}_X|$。"""
        assert Ensemble.uniform("abcd").redundancy() == pytest.approx(0.0)
        assert Ensemble(["a", "b"], [0.9, 0.1]).redundancy() > 0.0


class TestBinary:
    """T4：$H_2(p)$ 的三个定点。$p=0$ 与 $p=1$ 直接检验 $0\\log(1/0)\\equiv0$ 的约定。"""

    def test_确定事件的熵为零(self):
        assert Ensemble.binary(0.0).entropy() == pytest.approx(0.0)
        assert Ensemble.binary(1.0).entropy() == pytest.approx(0.0)

    def test_确定事件的熵仍等于信息量的期望(self):
        """$H$ 是 $h$ 的期望，这条关系在含零概率结果的系综上同样必须成立。"""
        for p in (0.0, 1.0):
            b = Ensemble.binary(p)
            assert b.expectation(b.shannon_information_content) == pytest.approx(b.entropy())

    def test_公平硬币为一比特(self):
        assert Ensemble.binary(0.5).entropy() == pytest.approx(1.0)

    def test_零概率结果的信息量为无穷(self):
        """约定管的是 $0\\times\\log(1/0)$ 这个**乘积**，不是 $\\log(1/0)$ 本身。"""
        assert Ensemble.binary(0.0).shannon_information_content(1) == math.inf


class TestDecomposability:
    """T5 / T6：式 (2.43)-(2.44)。分组重算一遍，必须与直算逐位相等。"""

    def test_书页33的三点分布(self):
        """式 (2.40)-(2.41)：$\\{1/2,1/4,1/4\\}$ 的熵是 1.5 bits。"""
        assert Ensemble([0, 1, 2], [0.5, 0.25, 0.25]).entropy() == pytest.approx(1.5)

    def test_两分与直算一致(self):
        """式 (2.42)：先揭晓「是不是 0」，再揭晓非零时是哪个。"""
        x = Ensemble([0, 1, 2], [0.5, 0.25, 0.25])
        assert x.decomposed_entropy([[0], [1, 2]]) == pytest.approx(x.entropy())

    def test_任意分组都与直算一致(self):
        x = english()
        vowels = list("aeiou")
        rest = [c for c in TABLE_2_9 if c not in vowels]
        assert x.decomposed_entropy([vowels, rest]) == pytest.approx(x.entropy())

    def test_example_2_13_是三组不是两组(self):
        """Example 2.13（书页 34）：数字 / 元音 / 辅音各 1/3，组内等概率。

        原文只把 (2.44) 写成两组，这里是三组 —— 分组数不是两个时同样成立，
        正是这道例题要示范的事。
        """
        numerals = [str(d) for d in range(10)]
        vowels = list("aeiou")
        consonants = list("bcdfghjklmnpqrstvwxyz")
        assert len(consonants) == 21

        outcomes = numerals + vowels + consonants
        probs = [1 / 3 / 10] * 10 + [1 / 3 / 5] * 5 + [1 / 3 / 21] * 21
        x = Ensemble(outcomes, probs)

        exact = math.log2(3) + math.log2(1050) / 3
        assert x.entropy() == pytest.approx(exact)
        assert x.decomposed_entropy([numerals, vowels, consonants]) == pytest.approx(exact)
        # 原文收尾写的是 "≃ log 30"，那是个约等号：差 0.023 bits。
        assert exact == pytest.approx(math.log2(30), abs=0.03)
        assert exact != pytest.approx(math.log2(30), abs=0.02)

    def test_分组必须是一个划分(self):
        x = Ensemble([0, 1, 2], [0.5, 0.25, 0.25])
        with pytest.raises(ValueError):
            x.decomposed_entropy([[0], [1]])
        with pytest.raises(ValueError):
            x.decomposed_entropy([[0, 1], [1, 2]])


class TestRelativeEntropy:
    """T7：式 (2.45)-(2.46)，Gibbs 不等式与两个方向的零概率边界。"""

    def test_自己与自己为零(self):
        p = Ensemble(["a", "b", "c"], [0.5, 0.3, 0.2])
        assert p.relative_entropy(p) == pytest.approx(0.0)

    def test_不同分布严格为正(self):
        p = Ensemble(["a", "b"], [0.5, 0.5])
        q = Ensemble(["a", "b"], [0.9, 0.1])
        assert p.relative_entropy(q) > 0.0

    def test_不对称(self):
        p = Ensemble(["a", "b"], [0.5, 0.5])
        q = Ensemble(["a", "b"], [0.9, 0.1])
        assert p.relative_entropy(q) != pytest.approx(q.relative_entropy(p))

    def test_Q为零而P不为零时发散(self):
        p = Ensemble(["a", "b"], [0.5, 0.5])
        q = Ensemble(["a", "b"], [1.0, 0.0])
        assert p.relative_entropy(q) == math.inf

    def test_P为零而Q不为零时该项不贡献(self):
        """反方向不发散：$0\\log(0/q)=0$，同一条 $0\\log 0\\equiv0$ 约定。"""
        p = Ensemble(["a", "b"], [1.0, 0.0])
        q = Ensemble(["a", "b"], [0.5, 0.5])
        assert p.relative_entropy(q) == pytest.approx(1.0)

    def test_字母表不同时拒绝计算(self):
        p = Ensemble(["a", "b"], [0.5, 0.5])
        q = Ensemble(["a", "c"], [0.5, 0.5])
        with pytest.raises(ValueError):
            p.relative_entropy(q)


class TestJensenEqualityConditions:
    """两条取等条件同源：Jensen 取等 $\\iff$ 喂进去的随机变量恒定。

    喂 $u=1/P(x)$ 得到「$P$ 均匀」（式 2.36），喂 $u=Q/P$ 得到「$P=Q$」（式 2.46）。
    条件是同一个，翻译出来的结论完全不同 —— 两边各钉一条，防止把其中一条的结论
    当成 Jensen 的通用取等条件。
    """

    def test_熵取到上界当且仅当均匀(self):
        assert Ensemble.uniform("abcd").entropy() == pytest.approx(math.log2(4))
        assert Ensemble(list("abcd"), [0.25, 0.25, 0.24, 0.26]).entropy() < math.log2(4)

    def test_相对熵为零当且仅当两分布相等(self):
        p = Ensemble(list("abcd"), [0.25, 0.25, 0.24, 0.26])
        same = Ensemble(list("abcd"), [0.25, 0.25, 0.24, 0.26])
        assert p.relative_entropy(same) == pytest.approx(0.0)
        # 均匀与否跟这条取等条件无关：均匀的 P 对着非均匀的 Q 一样为正。
        assert Ensemble.uniform("abcd").relative_entropy(p) > 0.0


class TestExpectation:
    """T10：Ex 2.21 与 Ex 2.22 的人类解答（`EXERCISES.md`）。"""

    def test_ex_2_21(self):
        x = Ensemble(["a", "b", "c"], [0.1, 0.2, 0.7])
        f = {"a": 10.0, "b": 5.0, "c": 10 / 7}
        assert x.expectation(lambda o: f[o]) == pytest.approx(3.0)
        assert x.expectation(lambda o: 1 / x.probability(o)) == pytest.approx(3.0)

    def test_ex_2_21_的_f_就是倒数概率(self):
        """两问答案相同不是巧合：题目给的 $f(x)$ 恰好就是 $1/P(x)$。"""
        x = Ensemble(["a", "b", "c"], [0.1, 0.2, 0.7])
        f = {"a": 10.0, "b": 5.0, "c": 10 / 7}
        for outcome, value in f.items():
            assert value == pytest.approx(1 / x.probability(outcome))

    @pytest.mark.parametrize("n", [1, 2, 3, 27])
    def test_ex_2_22_倒数概率的期望是字母表大小(self, n):
        x = Ensemble(list(range(n)), [1 / n] * n)
        assert x.expectation(lambda o: 1 / x.probability(o)) == pytest.approx(n)

    def test_ex_2_22_与分布无关(self):
        x = Ensemble(["a", "b", "c"], [0.1, 0.2, 0.7])
        assert x.expectation(lambda o: 1 / x.probability(o)) == pytest.approx(3)

    def test_零概率结果不参与期望(self):
        """$P(x)=0$ 的结果对期望没有贡献，$f$ 在那里取什么值都不该影响结果。

        与式 (2.35) 里 $0\\times\\log(1/0)\\equiv0$ 是同一条约定：$f$ 在零概率点
        常常无定义（$h$ 发散、$1/P$ 除零），所以那里根本不该求值。
        """
        x = Ensemble(["a", "b", "c"], [0.5, 0.5, 0.0])
        assert x.expectation(x.shannon_information_content) == pytest.approx(x.entropy())

    def test_ex_2_22_的答案是支撑集大小而非字母表大小(self):
        """字母表里混进零概率结果时，$\\mathbb{E}[1/P(x)]$ 数的是支撑集。

        原书解答（书页 43）直接写 $\\sum_{x\\in\\mathcal{A}_X}1=|\\mathcal{A}_X|$，
        没处理这个边界。
        """
        x = Ensemble(["a", "b", "c"], [0.5, 0.5, 0.0])
        assert x.expectation(lambda o: 1 / x.probability(o)) == pytest.approx(2.0)

    def test_ex_2_23(self):
        x = Ensemble(["a", "b", "c"], [0.1, 0.2, 0.7])
        g = {"a": 0.0, "b": 1.0, "c": 0.0}
        assert x.expectation(lambda o: g[o]) == pytest.approx(0.2)


class TestZipf:
    """T9 / T11：式 (2.56) 与 Ex 2.39。"""

    def test_截断点让分布恰好归一(self):
        """12367 不是随手取的整数：$0.1(\\ln 12367+\\gamma)=1.00000$。"""
        z = Ensemble.zipf()
        total = sum(z.probabilities)
        assert total == pytest.approx(1.0, abs=1e-5)
        assert total != pytest.approx(1.0, abs=1e-7)

    def test_每词熵(self):
        """Ex 2.39 的人类解答给 9.7267（丢了展开式的常数项），书页 46 给 9.7。"""
        assert Ensemble.zipf().entropy() == pytest.approx(9.71626, abs=1e-4)

    def test_服从zipf律(self):
        z = Ensemble.zipf()
        assert z.probability(1) == pytest.approx(0.1)
        assert z.probability(2) == pytest.approx(0.05)
        assert z.probability(12367) == pytest.approx(0.1 / 12367)


class TestConstruction:
    def test_长度不一致时拒绝(self):
        with pytest.raises(ValueError):
            Ensemble(["a", "b"], [1.0])

    def test_概率不归一时拒绝(self):
        with pytest.raises(ValueError):
            Ensemble(["a", "b"], [0.5, 0.4])

    def test_负概率时拒绝(self):
        with pytest.raises(ValueError):
            Ensemble(["a", "b"], [1.5, -0.5])

    def test_非有限概率被拒绝(self):
        """NaN 与任何数比较都是 False，会把「非负」和「归一」两道校验**一起**绕过去。

        绕过去之后错误不会停在构造处：`entropy()` 里的 `if p > 0.0` 同样对 NaN 恒假，
        于是那一项被静默跳过，算出一个偏低却不报错的熵。
        """
        with pytest.raises(ValueError):
            Ensemble(["a", "b"], [float("nan"), 1.0])
        with pytest.raises(ValueError):
            Ensemble(["a", "b"], [float("inf"), 1.0])

    def test_结果重复时拒绝(self):
        with pytest.raises(ValueError):
            Ensemble(["a", "a"], [0.5, 0.5])

    def test_未知结果的概率为零(self):
        assert Ensemble(["a", "b"], [0.5, 0.5]).probability("z") == 0.0
