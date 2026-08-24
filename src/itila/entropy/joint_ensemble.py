"""联合系综 $XY$：边缘化、条件化与联合熵。"""

from __future__ import annotations

import math
from collections.abc import Hashable, Mapping

from itila.entropy.ensemble import DEFAULT_NORMALIZATION_TOL, Ensemble


class JointEnsemble:
    """两个变量的联合分布 $P(x,y)$，键是 $(x,y)$ 对。"""

    def __init__(
        self,
        joint: Mapping[tuple[Hashable, Hashable], float],
        *,
        tol: float = DEFAULT_NORMALIZATION_TOL,
    ) -> None:
        # 与 Ensemble 同一道防线：NaN 比较恒假，不先拦住它，下面两道校验会被一起绕过。
        if any(not math.isfinite(p) for p in joint.values()):
            raise ValueError("概率必须是有限实数，收到 NaN 或 inf")
        if any(p < 0.0 for p in joint.values()):
            raise ValueError("概率不能为负")
        total = math.fsum(joint.values())
        if abs(total - 1.0) > tol:
            raise ValueError(f"概率和为 {total!r}，与 1 相差超过容差 {tol!r}")

        self._tol = tol
        self._joint = dict(joint)
        # 字母表按首次出现定序，让边缘系综的结果顺序可复现。
        self._alphabet_x = list(dict.fromkeys(x for x, _ in joint))
        self._alphabet_y = list(dict.fromkeys(y for _, y in joint))

    @property
    def joint(self) -> dict[tuple[Hashable, Hashable], float]:
        return dict(self._joint)

    def probability(self, x: Hashable, y: Hashable) -> float:
        return self._joint.get((x, y), 0.0)

    def marginal_x(self) -> Ensemble:
        """$P(x)=\\sum_y P(x,y)$（式 2.4）。

        沿用本对象构造时的归一容差：联合分布的归一残差会**原样**传到边缘分布上，
        用更紧的容差去卡它，等于让一个已经构造成功的对象被自己的方法否掉。
        """
        probs = [
            math.fsum(self.probability(x, y) for y in self._alphabet_y) for x in self._alphabet_x
        ]
        return Ensemble(self._alphabet_x, probs, tol=self._tol)

    def marginal_y(self) -> Ensemble:
        probs = [
            math.fsum(self.probability(x, y) for x in self._alphabet_x) for y in self._alphabet_y
        ]
        return Ensemble(self._alphabet_y, probs, tol=self._tol)

    def conditional_x_given_y(self, y: Hashable) -> Ensemble:
        """$P(x\\mid y)=P(x,y)/P(y)$（式 2.6）。$P(y)=0$ 时条件概率无定义。"""
        p_y = math.fsum(self.probability(x, y) for x in self._alphabet_x)
        if p_y == 0.0:
            raise ValueError(f"P(y={y!r}) 为 0，条件概率无定义")
        return Ensemble(self._alphabet_x, [self.probability(x, y) / p_y for x in self._alphabet_x])

    def joint_entropy(self) -> float:
        """$H(X,Y)=\\sum_{xy}P(x,y)\\log\\frac{1}{P(x,y)}$（式 2.38）。"""
        return math.fsum(p * math.log2(1.0 / p) for p in self._joint.values() if p > 0.0)

    def is_independent(self, tol: float = 1e-12) -> bool:
        """逐点检查 $P(x,y)=P(x)P(y)$。

        式 (2.39) 的可加性与独立是 **iff**，所以这个判据与
        「$H(X,Y)=H(X)+H(Y)$」必然同真同假；按定义直接判，
        而不是拿熵的相等去反推 —— 那会把要验证的等价关系当成前提。
        """
        px, py = self.marginal_x(), self.marginal_y()
        return all(
            math.isclose(self.probability(x, y), px.probability(x) * py.probability(y), abs_tol=tol)
            for x in self._alphabet_x
            for y in self._alphabet_y
        )
