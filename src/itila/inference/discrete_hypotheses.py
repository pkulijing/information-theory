"""有限假设集上的贝叶斯推断。"""

from __future__ import annotations

import math
from collections.abc import Callable, Hashable, Sequence

from itila.entropy.ensemble import Ensemble


class DiscreteHypotheses:
    """一组互斥穷尽的假设加上它们的先验。

    Example 2.3（Jo 的检测，两个假设）与 Example 2.6（十一个坛子）
    是同一个对象的两次实例化。
    """

    def __init__(self, hypotheses: Sequence[Hashable], prior: Sequence[float]) -> None:
        # 先验本身就是一个系综，构造校验（长度、重复、非负、归一）直接复用它的。
        self._prior = Ensemble(hypotheses, prior)

    @property
    def hypotheses(self) -> tuple[Hashable, ...]:
        return self._prior.outcomes

    @property
    def prior(self) -> Ensemble:
        return self._prior

    def _weights(self, likelihood: Callable[[Hashable], float]) -> list[float]:
        """未归一的后验权重 $P(h)P(D\\mid h)$。"""
        weights = []
        for h in self._prior.outcomes:
            lik = likelihood(h)
            if not math.isfinite(lik):
                raise ValueError(f"假设 {h!r} 的似然为 {lik!r}，似然必须是有限实数")
            if lik < 0.0:
                raise ValueError(f"假设 {h!r} 的似然为 {lik!r}，似然不能为负")
            weights.append(self._prior.probability(h) * lik)
        return weights

    def evidence(self, likelihood: Callable[[Hashable], float]) -> float:
        """$P(D)=\\sum_h P(h)P(D\\mid h)$（式 2.27 的分母 / 式 2.24）。"""
        return math.fsum(self._weights(likelihood))

    def posterior(self, likelihood: Callable[[Hashable], float]) -> Ensemble:
        """$P(h\\mid D)$（式 2.25-2.28），返回一个系综。

        后验本身就是系综，于是「它有多集中」可以直接 `.entropy()` 量出来。
        似然只要差一个与假设无关的常数因子就够，归一化会把它约掉 —— 这是似然原理
        （书页 32）在实现上的落点：调用方不必把似然归一。
        """
        weights = self._weights(likelihood)
        total = math.fsum(weights)
        if total == 0.0:
            raise ValueError("所有假设的似然都是 0，后验无定义")
        return Ensemble(self._prior.outcomes, [w / total for w in weights])

    def predictive(
        self,
        likelihood: Callable[[Hashable], float],
        predict: Callable[[Hashable], float],
    ) -> float:
        """对假设边缘化后的预测（式 2.29-2.31）。

        $\\sum_h P(h\\mid D)\\,P(\\text{next}\\mid h)$ —— 把假设的不确定性算进去。
        """
        return self.posterior(likelihood).expectation(predict)

    def most_probable(self, likelihood: Callable[[Hashable], float]) -> Hashable:
        """后验最大的那个假设。

        **这个方法存在的唯一理由是与 `predictive` 对照。** 书页 29 的 Comment 段
        批评的正是「先挑最可能的假设、再假装它为真去预测」这套做法；两条路线给出
        不同的数，而边缘化那条 "leads to slightly more moderate, less extreme predictions"。
        留着它不是为了用。
        """
        posterior = self.posterior(likelihood)
        return max(posterior.outcomes, key=posterior.probability)
