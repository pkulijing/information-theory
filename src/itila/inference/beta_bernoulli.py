"""连续偏置参数 $f$ 的贝叶斯推断（Example 2.7 的弯硬币、Ex 2.8）。"""

from __future__ import annotations

import math


class BetaBernoulli:
    """$\\mathrm{Beta}(\\alpha,\\beta)$ 先验下对伯努利偏置 $f$ 的推断。

    均匀先验 $P(f)=1$ 即 $\\mathrm{Beta}(1,1)$，也是本书 2.3 节用的那个。
    """

    def __init__(self, alpha: float = 1.0, beta: float = 1.0) -> None:
        if alpha <= 0.0 or beta <= 0.0:
            raise ValueError(f"先验参数必须为正，收到 alpha={alpha!r}, beta={beta!r}")
        self._alpha = alpha
        self._beta = beta

    @staticmethod
    def _log_beta_function(a: float, b: float) -> float:
        """$\\ln B(a,b)=\\ln\\Gamma(a)+\\ln\\Gamma(b)-\\ln\\Gamma(a+b)$。

        **返回的是对数，不是 $B(a,b)$ 本身。** $B$ 在 $N$ 上千时就下溢为 0
        （实测 $B(601,601)$ 已是 `0.0`，而 float64 最小正规数约 $2.2\\times10^{-308}$），
        随后 `math.log(norm)` 必炸 `math domain error` —— 而密度值本身完全在可表示范围内
        （那一点的峰值只有 27.7），炸掉的只是中间那一步。所以归一化常数全程留在 log 域，
        不 exp 完再 log 回去。

        走 `lgamma` 而不是阶乘：形状参数一大阶乘就溢出，而这里只需要它们的比值；
        且 $\\Gamma$ 对非整数形状参数照样有定义，阶乘没有。

        名字带 `_function` 后缀不是啰嗦：实例属性 `self._beta` 是先验参数 $\\beta$，
        同名的话这个方法会被那个 float **静默遮蔽**，直到调用时才炸
        `'float' object is not callable`。
        """
        return math.lgamma(a) + math.lgamma(b) - math.lgamma(a + b)

    @classmethod
    def beta_integral(cls, f_a: float, f_b: float) -> float:
        """$\\int_0^1 p^{F_a}(1-p)^{F_b}\\,dp=\\frac{\\Gamma(F_a+1)\\Gamma(F_b+1)}{\\Gamma(F_a+F_b+2)}$（式 2.32）。"""
        if f_a < 0.0 or f_b < 0.0:
            raise ValueError(f"指数不能为负，收到 {f_a!r}, {f_b!r}")
        return math.exp(cls._log_beta_function(f_a + 1.0, f_b + 1.0))

    def _shape(self, heads: int, tails: int) -> tuple[float, float]:
        """后验仍是 Beta，参数由数据平移 —— 共轭性就是这一行。"""
        if heads < 0 or tails < 0:
            raise ValueError(f"计数不能为负，收到 heads={heads!r}, tails={tails!r}")
        return self._alpha + heads, self._beta + tails

    def posterior_density(self, f: float, heads: int, tails: int) -> float:
        """$P(f\\mid n_H,N)$ 的密度。

        **密度不是概率**：它有量纲（与 $f$ 的量纲互逆），取值大于 1 是正常的
        （书页 30 边注）。均匀先验本身就是一个恒等于 1 的密度，数据只会让它更尖。
        """
        if not 0.0 <= f <= 1.0:
            raise ValueError(f"f 必须落在 [0, 1]，收到 {f!r}")
        a, b = self._shape(heads, tails)
        log_norm = self._log_beta_function(a, b)
        # 端点上 log 无定义，只能分开写：那里的密度只由靠近它的那个形状参数决定。
        if f == 0.0:
            return self._endpoint_density(a, log_norm)
        if f == 1.0:
            return self._endpoint_density(b, log_norm)
        log_density = (a - 1.0) * math.log(f) + (b - 1.0) * math.log1p(-f) - log_norm
        return math.exp(log_density)

    @staticmethod
    def _endpoint_density(shape: float, log_norm: float) -> float:
        """区间端点处的密度：形状参数大于 1 时压到 0，等于 1 时是常数，小于 1 时发散。"""
        if shape > 1.0:
            return 0.0
        if shape == 1.0:
            return math.exp(-log_norm)
        return math.inf

    def posterior_mean(self, heads: int, tails: int) -> float:
        """$\\mathbb{E}[f\\mid n_H,N]=\\frac{\\alpha+n_H}{\\alpha+\\beta+N}$。"""
        a, b = self._shape(heads, tails)
        return a / (a + b)

    def posterior_mode(self, heads: int, tails: int) -> float:
        """后验密度的极大值点。均匀先验下就是频率 $n_H/N$。

        **与 `posterior_mean` 是两个不同的数**，这正是书页 29 Comment 段的论点在
        连续情形下的形态：挑峰值给频率，边缘化给 $\\frac{n_H+1}{N+2}$。
        """
        a, b = self._shape(heads, tails)
        if a > 1.0 and b > 1.0:
            return (a - 1.0) / (a + b - 2.0)
        if a <= 1.0 < b:
            return 0.0
        if b <= 1.0 < a:
            return 1.0
        raise ValueError(
            f"后验 Beta({a}, {b}) 没有唯一的极大值点"
            "（两端都不小于密度峰值时，「挑峰值」这套做法本身无从谈起）"
        )

    def predictive_head(self, heads: int, tails: int) -> float:
        """$P(x_{N+1}{=}H\\mid n_H,N)$，对 $f$ 边缘化后的预测。

        伯努利似然下它恰好等于后验均值；均匀先验下即 $\\frac{n_H+1}{N+2}$，
        也就是拉普拉斯继承规则。
        """
        return self.posterior_mean(heads, tails)
