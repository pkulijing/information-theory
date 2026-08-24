"""连续偏置参数 $f$ 的贝叶斯推断：Example 2.7（弯硬币）与 Ex 2.8。

均匀先验 $P(f)=1$ 即 $\\mathrm{Beta}(1,1)$。零依赖：beta 积分用 `math.lgamma`，
归一自检用梯形积分，不引 scipy。
"""

import math

import pytest

from itila.inference.beta_bernoulli import BetaBernoulli

#: Ex 2.8 的四个 case 与人类的解答（`EXERCISES.md`）：$(N, n_H)$ → $P(x_{N+1}{=}H)$。
EX_2_8 = {(3, 0): 0.2, (3, 2): 0.6, (10, 3): 1 / 3, (300, 29): 30 / 302}


def uniform_prior() -> BetaBernoulli:
    return BetaBernoulli()


class TestBetaIntegral:
    """I7：式 (2.32)，$\\int_0^1 p^{F_a}(1-p)^{F_b}\\,dp=\\frac{F_a!F_b!}{(F_a+F_b+1)!}$。"""

    @pytest.mark.parametrize(
        ("f_a", "f_b"),
        [(0, 0), (1, 0), (0, 1), (3, 7), (2, 2), (5, 1), (10, 10)],
    )
    def test_lgamma版与阶乘形式逐位一致(self, f_a, f_b):
        got = BetaBernoulli.beta_integral(f_a, f_b)
        want = math.factorial(f_a) * math.factorial(f_b) / math.factorial(f_a + f_b + 1)
        assert got == pytest.approx(want, rel=1e-12)

    def test_均匀先验下的证据是1除以N加1(self):
        """$P(n_H\\mid N)=\\binom{N}{n_H}\\int f^{n_H}(1-f)^{N-n_H}df=\\frac{1}{N+1}$。

        人类做 Ex 2.8 时是把它**倒推**出来的（令两个预测概率之和为 1），正面算同样得这个数。
        """
        for n, k in ((3, 0), (3, 2), (10, 3)):
            evidence = math.comb(n, k) * BetaBernoulli.beta_integral(k, n - k)
            assert evidence == pytest.approx(1 / (n + 1))


class TestPosteriorDensity:
    """I6：后验密度。注意书页 30 的边注 —— 密度可以大于 1。"""

    def test_在单位区间上积分为1(self):
        bb = uniform_prior()
        for heads, tails in ((0, 3), (2, 1), (3, 7)):
            steps = 20_000
            xs = [i / steps for i in range(steps + 1)]
            ys = [bb.posterior_density(x, heads, tails) for x in xs]
            area = sum((ys[i] + ys[i + 1]) / 2 / steps for i in range(steps))
            assert area == pytest.approx(1.0, abs=1e-6)

    def test_密度可以大于1(self):
        """密度不是概率，它有量纲（与 $f$ 的量纲互逆），超过 1 不是算错了。"""
        assert uniform_prior().posterior_density(0.3, 3, 7) > 1.0

    def test_均匀先验在没有数据时处处为1(self):
        bb = uniform_prior()
        for f in (0.0, 0.25, 0.5, 0.99, 1.0):
            assert bb.posterior_density(f, 0, 0) == pytest.approx(1.0)

    def test_数据越多后验越尖(self):
        """峰值随 $N$ 增大而升高 —— 「$N$ 小时后验很宽、$N$ 大时收紧」的可执行形式。"""
        bb = uniform_prior()
        peaks = [bb.posterior_density(0.3, k, round(k * 7 / 3)) for k in (3, 30, 300)]
        assert peaks[0] < peaks[1] < peaks[2]

    def test_大N下密度仍算得出来(self):
        """归一化常数在 $N$ 上千时会**下溢为 0**，必须全程留在 log 域，不能 exp 完再 log 回去。

        实测 $B(601,601)$ 已经是 `0.0`（float64 最小正规数约 $2.2\\times10^{-308}$），
        而峰值密度只有 27.7 —— 值本身完全在可表示范围内，炸掉的是中间那一步。
        对照：同样的 $N$ 下 `posterior_mean` / `posterior_mode` / `predictive_head` 都算得出。
        """
        bb = uniform_prior()
        peak = bb.posterior_density(0.5, 600, 600)
        assert math.isfinite(peak)
        assert peak == pytest.approx(27.6568, abs=1e-4)

        # 独立的第二意见：大 $N$ 下后验趋于正态，峰值 $\\approx 1/\\sqrt{2\\pi\\sigma^2}$。
        a = b = 601.0
        var = a * b / ((a + b) ** 2 * (a + b + 1))
        assert peak == pytest.approx(1 / math.sqrt(2 * math.pi * var), rel=1e-3)

    def test_区间外拒绝(self):
        with pytest.raises(ValueError):
            uniform_prior().posterior_density(1.5, 1, 1)


class TestPrediction:
    """I5：Ex 2.8 的四个 case，期望值是人类算的。"""

    @pytest.mark.parametrize(("case", "want"), sorted(EX_2_8.items()))
    def test_ex_2_8(self, case, want):
        n, heads = case
        assert uniform_prior().predictive_head(heads, n - heads) == pytest.approx(want, abs=5e-5)

    def test_就是拉普拉斯继承规则(self):
        """均匀先验下 $P(x_{N+1}{=}H)=\\frac{n_H+1}{N+2}$，对任意 $(n_H,N)$ 成立。"""
        bb = uniform_prior()
        for heads in range(6):
            for tails in range(6):
                want = (heads + 1) / (heads + tails + 2)
                assert bb.predictive_head(heads, tails) == pytest.approx(want)

    def test_没有数据时预测是一半(self):
        assert uniform_prior().predictive_head(0, 0) == pytest.approx(0.5)


class TestModeVersusMean:
    """后验的**极大值点**不是**预测概率** —— 本章推断线的论点，在连续情形下的形态。

    挑峰值给 $n_H/N$，边缘化给 $\\frac{n_H+1}{N+2}$。$N$ 小时差得远，$N$ 大时才靠拢。
    """

    def test_峰值点是频率(self):
        bb = uniform_prior()
        for heads, tails in ((2, 1), (3, 7), (29, 271)):
            assert bb.posterior_mode(heads, tails) == pytest.approx(heads / (heads + tails))

    def test_均值是预测概率(self):
        bb = uniform_prior()
        for heads, tails in ((0, 3), (2, 1), (3, 7), (29, 271)):
            assert bb.posterior_mean(heads, tails) == pytest.approx(
                bb.predictive_head(heads, tails)
            )

    def test_两条路线给出不同的数且随N靠拢(self):
        bb = uniform_prior()
        gaps = []
        for heads, tails in ((3, 0), (30, 0), (300, 0)):
            mode = bb.posterior_mode(heads, tails)
            mean = bb.posterior_mean(heads, tails)
            assert mode != pytest.approx(mean, abs=1e-6)
            gaps.append(abs(mode - mean))
        assert gaps[0] > gaps[1] > gaps[2]

    def test_没有数据时峰值无定义(self):
        """均匀分布没有唯一的极大值点 —— 这时「挑峰值」这套做法本身就无从谈起。"""
        with pytest.raises(ValueError):
            uniform_prior().posterior_mode(0, 0)


class TestConstruction:
    def test_非正的先验参数被拒绝(self):
        with pytest.raises(ValueError):
            BetaBernoulli(alpha=0.0)
        with pytest.raises(ValueError):
            BetaBernoulli(beta=-1.0)

    def test_负的计数被拒绝(self):
        with pytest.raises(ValueError):
            uniform_prior().predictive_head(-1, 3)

    def test_小于1的先验参数也能算密度(self):
        """Jeffreys 先验 $\\mathrm{Beta}(1/2,1/2)$ 是合法构造，密度必须算得出来。

        它的形状参数小于 1，端点处密度发散 —— 这不是错误，是这个先验的样子。
        """
        bb = BetaBernoulli(alpha=0.5, beta=0.5)
        assert bb.posterior_density(0.5, 0, 0) == pytest.approx(2 / math.pi)
        assert bb.posterior_density(0.0, 0, 0) == math.inf
        assert bb.predictive_head(0, 0) == pytest.approx(0.5)

    def test_非均匀先验也能用(self):
        """$\\mathrm{Beta}(\\alpha,\\beta)$ 下预测是 $\\frac{n_H+\\alpha}{N+\\alpha+\\beta}$。"""
        bb = BetaBernoulli(alpha=2.0, beta=5.0)
        assert bb.predictive_head(3, 7) == pytest.approx((3 + 2) / (10 + 7))
