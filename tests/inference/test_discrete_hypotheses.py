"""有限假设集上的贝叶斯推断：Example 2.3、2.6、2.10、2.11。

期望值来源：**除 Examples 2.10 / 2.11 外全部是书上直接印出的数** ——
式 (2.15)、式 (2.18)、图 2.6、式 (2.31)、书页 29 Comment 段。
那两题的出处另有说明，见 `TestLikelihoodPrinciple` 的 docstring。
"""

import math

import pytest

from itila.entropy.ensemble import Ensemble
from itila.inference.discrete_hypotheses import DiscreteHypotheses

#: 图 2.6（书页 28）：$n_B=3, N=10$ 时 $u$ 的后验，原书按两位有效数字印。
FIGURE_2_6 = {
    0: 0.0,
    1: 0.063,
    2: 0.22,
    3: 0.29,
    4: 0.24,
    5: 0.13,
    6: 0.047,
    7: 0.0099,
    8: 0.00086,
    9: 0.0000096,
    10: 0.0,
}


def urns() -> DiscreteHypotheses:
    """Example 2.6：十一个坛子，坛 $u$ 装 $u$ 个黑球、$10-u$ 个白球，先验均匀。"""
    return DiscreteHypotheses(list(range(11)), [1 / 11] * 11)


def draws_likelihood(n_black: int, n_draws: int):
    """$P(n_B\\mid u,N)=\\binom{N}{n_B}f_u^{n_B}(1-f_u)^{N-n_B}$（式 2.23），$f_u=u/10$。"""

    def likelihood(u: int) -> float:
        f = u / 10
        return math.comb(n_draws, n_black) * f**n_black * (1 - f) ** (n_draws - n_black)

    return likelihood


class TestJoTest:
    """I1：Example 2.3（书页 25），检测 95% 可靠、患病率 1%。"""

    def hypotheses(self) -> DiscreteHypotheses:
        return DiscreteHypotheses(["healthy", "ill"], [0.99, 0.01])

    def positive(self, a: str) -> float:
        """$P(b{=}1\\mid a)$，式 (2.13)。"""
        return 0.95 if a == "ill" else 0.05

    def test_阳性后患病概率是16个百分点(self):
        """式 (2.18)：$P(a{=}1\\mid b{=}1)=0.16$ —— 不是 95%。"""
        post = self.hypotheses().posterior(self.positive)
        assert post.probability("ill") == pytest.approx(0.16, abs=0.005)

    def test_证据是阳性结果的边缘概率(self):
        """式 (2.15)：$P(b{=}1)=0.95\\times0.01+0.05\\times0.99$。"""
        assert self.hypotheses().evidence(self.positive) == pytest.approx(0.059)

    def test_后验是一个系综(self):
        """后验本身就是系综，于是「它有多集中」可以直接量出来。"""
        post = self.hypotheses().posterior(self.positive)
        assert isinstance(post, Ensemble)
        assert post.entropy() < math.log2(2)


class TestElevenUrns:
    """I2 / I3：Example 2.6 及其 continued（书页 28-29）。"""

    def test_后验逐个对上图2_6(self):
        """图 2.6 按**两位有效数字**印，所以判据是「末位半个单位」，不是拍一个容差。

        0.29 那格实测 0.29322 —— 差了 0.0032，任何比末位半单位更紧的容差都会误判成错。
        """
        post = urns().posterior(draws_likelihood(3, 10))
        for u, printed in FIGURE_2_6.items():
            if printed == 0.0:
                assert post.probability(u) == 0.0
                continue
            half_ulp = 0.5 * 10 ** (math.floor(math.log10(printed)) - 1)
            assert post.probability(u) == pytest.approx(printed, abs=half_ulp)

    def test_两端的后验恰好为零(self):
        """书页 28 明说：坛 0 抽不出黑球，坛 10 没有白球，两端后验都是 0。"""
        post = urns().posterior(draws_likelihood(3, 10))
        assert post.probability(0) == 0.0
        assert post.probability(10) == 0.0

    def test_证据(self):
        """书页 28：$P(n_B{=}3\\mid N{=}10)=0.083$。"""
        assert urns().evidence(draws_likelihood(3, 10)) == pytest.approx(0.083, abs=5e-4)

    def test_边缘化的预测(self):
        """式 (2.31)：$P(\\text{下一个是黑}\\mid n_B{=}3,N{=}10)=0.333$。"""
        got = urns().predictive(draws_likelihood(3, 10), lambda u: u / 10)
        assert got == pytest.approx(0.333, abs=5e-4)

    def test_挑峰值的预测给出另一个数(self):
        """书页 29 Comment 段批评的那条路：先挑 $u=3$，再假装它为真 → 0.3。

        两个数都印在书上。它们不相等，正是这一节的论点 ——
        边缘化「leads to slightly more moderate, less extreme predictions」。
        """
        h = urns()
        best = h.most_probable(draws_likelihood(3, 10))
        assert best == 3
        assert best / 10 == pytest.approx(0.3)

        marginalized = h.predictive(draws_likelihood(3, 10), lambda u: u / 10)
        assert marginalized != pytest.approx(best / 10, abs=1e-3)
        assert marginalized > best / 10


class TestLikelihoodPrinciple:
    """I4：Examples 2.10 / 2.11（书页 31，**书上没有解答**）。

    两个坛子问题的内容天差地别（3 个球 vs 500 个球、两种颜色 vs 九种颜色），
    但答案相同 —— 书页 32 的追问就是「Does each answer depend on the detailed
    contents of each urn?」。这就是似然原理。

    **出处提醒：这两个 $1/3$ 是从书页 31 的题面推出来的，不是一份独立记录下来的答案。**
    书上没有解答页；人类做完后写在纸质书上、明确不再誊进仓库（见 `EXERCISES.md` 该节）。
    所以本节测的是「代码算出的后验与题面给的坛子构成自洽」，
    **不是**「代码与一份独立算出的数相符」—— 后者需要那两个数被写下来才谈得上。
    """

    def two_urns(self) -> DiscreteHypotheses:
        return DiscreteHypotheses(["A", "B"], [0.5, 0.5])

    def test_example_2_10(self):
        """A 三球一黑，B 三球两黑。"""
        black = {"A": 1 / 3, "B": 2 / 3}
        post = self.two_urns().posterior(lambda u: black[u])
        assert post.probability("A") == pytest.approx(1 / 3)

    def test_example_2_11(self):
        """A 五球一黑，B 五百球两百黑。其余颜色一概不进似然。"""
        black = {"A": 1 / 5, "B": 200 / 500}
        post = self.two_urns().posterior(lambda u: black[u])
        assert post.probability("A") == pytest.approx(1 / 3)

    def test_似然只差一个常数因子时后验不变(self):
        """似然乘上任何与假设无关的常数，后验一个字都不变 —— 归一化会把它约掉。"""
        black = {"A": 1 / 3, "B": 2 / 3}
        base = self.two_urns().posterior(lambda u: black[u])
        scaled = self.two_urns().posterior(lambda u: 137.0 * black[u])
        assert scaled.probability("A") == pytest.approx(base.probability("A"))


class TestConstruction:
    def test_先验不归一时拒绝(self):
        with pytest.raises(ValueError):
            DiscreteHypotheses(["a", "b"], [0.5, 0.4])

    def test_似然全为零时证据为零且后验无定义(self):
        h = DiscreteHypotheses(["a", "b"], [0.5, 0.5])
        assert h.evidence(lambda _: 0.0) == 0.0
        with pytest.raises(ValueError):
            h.posterior(lambda _: 0.0)

    def test_非有限的似然被拒绝(self):
        """`inf` 与 `nan` 破坏归一化契约的方式跟负似然一样，得在同一处拦下。

        不拦的话 `inf` 会在归一化时变成 `nan`，而 `nan` 能穿过 `Ensemble` 的全部构造校验
        （NaN 比较恒假），错误一路静默传到熵值上。
        """
        h = DiscreteHypotheses(["a", "b"], [0.5, 0.5])
        for bad in (math.inf, math.nan):
            with pytest.raises(ValueError):
                h.posterior(lambda u, bad=bad: bad if u == "a" else 1.0)

    def test_似然为负时拒绝(self):
        h = DiscreteHypotheses(["a", "b"], [0.5, 0.5])
        with pytest.raises(ValueError):
            h.posterior(lambda u: -1.0 if u == "a" else 1.0)
