"""联合系综：边缘化、条件化、$H(X,Y)$ 与式 (2.39) 的可加性。

式 (2.39) 原文写的是 **iff**：可加性成立**当且仅当**独立。正向是计算便利，
反向是判据 —— 两个方向各钉一条，别只测正向。
"""

import math

import pytest

from itila.entropy.ensemble import Ensemble
from itila.entropy.joint_ensemble import JointEnsemble


def independent() -> JointEnsemble:
    """$P(x)=\\{0.5,0.5\\}$ 与 $P(y)=\\{0.25,0.75\\}$ 的乘积。"""
    return JointEnsemble(
        {
            (0, "u"): 0.5 * 0.25,
            (0, "v"): 0.5 * 0.75,
            (1, "u"): 0.5 * 0.25,
            (1, "v"): 0.5 * 0.75,
        }
    )


def dependent() -> JointEnsemble:
    """与上面边缘完全相同，但 $y$ 随 $x$ 变 —— 用来验证判独立不能只看边缘。"""
    return JointEnsemble(
        {
            (0, "u"): 0.20,
            (0, "v"): 0.30,
            (1, "u"): 0.05,
            (1, "v"): 0.45,
        }
    )


class TestMarginals:
    def test_边缘分布(self):
        j = independent()
        assert j.marginal_x().probability(0) == pytest.approx(0.5)
        assert j.marginal_y().probability("v") == pytest.approx(0.75)

    def test_两个联合系综的边缘可以完全相同(self):
        """独立与否是联合分布的性质，边缘分布看不出来。"""
        a, b = independent(), dependent()
        for outcome in (0, 1):
            assert a.marginal_x().probability(outcome) == pytest.approx(
                b.marginal_x().probability(outcome)
            )
        for outcome in ("u", "v"):
            assert a.marginal_y().probability(outcome) == pytest.approx(
                b.marginal_y().probability(outcome)
            )

    def test_边缘是一个合法系综(self):
        assert isinstance(independent().marginal_x(), Ensemble)


class TestConditional:
    def test_独立时条件分布与边缘相同(self):
        j = independent()
        for y in ("u", "v"):
            cond = j.conditional_x_given_y(y)
            assert cond.probability(0) == pytest.approx(j.marginal_x().probability(0))

    def test_相关时条件分布随条件变化(self):
        j = dependent()
        assert j.conditional_x_given_y("u").probability(0) == pytest.approx(0.8)
        assert j.conditional_x_given_y("v").probability(0) == pytest.approx(0.4)

    def test_条件概率为零的条件无定义(self):
        j = JointEnsemble({(0, "u"): 1.0, (0, "v"): 0.0})
        with pytest.raises(ValueError):
            j.conditional_x_given_y("v")


class TestAdditivity:
    """T8：式 (2.39) 的两个方向。"""

    def test_独立时可加(self):
        j = independent()
        assert j.joint_entropy() == pytest.approx(
            j.marginal_x().entropy() + j.marginal_y().entropy()
        )

    def test_不独立时严格小于两个边缘熵之和(self):
        """这就是 iff 的反向：可加性一旦成立就必然独立。"""
        j = dependent()
        assert j.joint_entropy() < j.marginal_x().entropy() + j.marginal_y().entropy()

    def test_判独立(self):
        assert independent().is_independent()
        assert not dependent().is_independent()

    def test_可加与独立永远同真同假(self):
        for j in (independent(), dependent()):
            additive = math.isclose(
                j.joint_entropy(),
                j.marginal_x().entropy() + j.marginal_y().entropy(),
                abs_tol=1e-12,
            )
            assert additive is j.is_independent()

    def test_联合熵不小于任一边缘熵(self):
        for j in (independent(), dependent()):
            assert j.joint_entropy() >= j.marginal_x().entropy() - 1e-12
            assert j.joint_entropy() >= j.marginal_y().entropy() - 1e-12


class TestConstruction:
    def test_不归一时拒绝(self):
        with pytest.raises(ValueError):
            JointEnsemble({(0, "u"): 0.5})

    def test_放宽的容差要贯穿到边缘分布(self):
        """构造时放宽的容差是这个对象自己的承诺，它的方法不能拿一个更紧的容差把自己否掉。

        联合分布的归一残差会原样传到边缘分布上 —— 用四舍五入过的数据建联合系综
        （本仓已有先例：表 2.9 与截断的 Zipf 律），边缘化就会撞上这条。
        """
        j = JointEnsemble(
            {(0, "u"): 0.30005, (0, "v"): 0.20, (1, "u"): 0.20, (1, "v"): 0.30},
            tol=1e-3,
        )
        assert j.marginal_x().probability(0) == pytest.approx(0.50005)
        assert j.marginal_y().probability("u") == pytest.approx(0.50005)

    def test_非有限概率被拒绝(self):
        """与 `Ensemble` 同一个洞：NaN 比较恒假，会把「非负」和「归一」一起绕过去。"""
        with pytest.raises(ValueError):
            JointEnsemble({(0, "u"): float("nan"), (0, "v"): 1.0})
        with pytest.raises(ValueError):
            JointEnsemble({(0, "u"): float("inf"), (0, "v"): 1.0})

    def test_负概率时拒绝(self):
        with pytest.raises(ValueError):
            JointEnsemble({(0, "u"): 1.5, (0, "v"): -0.5})
