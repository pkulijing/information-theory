"""系综 $X\\equiv(x,\\mathcal{A}_X,\\mathcal{P}_X)$ 及其熵。"""

from __future__ import annotations

import math
from collections.abc import Callable, Hashable, Iterable, Sequence

#: 归一化默认容差。
#:
#: 取得这么紧是为了让「概率和不为 1」立刻报错；书上按四位小数印的表
#: （表 2.9 实测和为 1.0002）与截断的 Zipf 律（式 2.56，和为 1.0000043）
#: 都达不到这个精度，构造它们时显式放宽 —— 放宽这件事本身要写在调用处，
#: 而不是默默把默认值调松。
DEFAULT_NORMALIZATION_TOL = 1e-9


class Ensemble:
    """一个离散系综：结果集合 $\\mathcal{A}_X$ 加上它们的概率 $\\mathcal{P}_X$。"""

    def __init__(
        self,
        outcomes: Sequence[Hashable],
        probabilities: Sequence[float],
        *,
        tol: float = DEFAULT_NORMALIZATION_TOL,
    ) -> None:
        if len(outcomes) != len(probabilities):
            raise ValueError(f"结果与概率个数不一致：{len(outcomes)} vs {len(probabilities)}")
        if len(set(outcomes)) != len(outcomes):
            raise ValueError("结果集合里有重复元素")
        # 必须先拦非有限值：NaN 与任何数比较都是 False，「非负」和「归一」两道校验会被它
        # 一起绕过去；绕过去之后 entropy() 里的 `p > 0.0` 同样恒假，那一项被静默跳过，
        # 最后只表现为一个偏低却不报错的熵。
        if any(not math.isfinite(p) for p in probabilities):
            raise ValueError("概率必须是有限实数，收到 NaN 或 inf")
        if any(p < 0.0 for p in probabilities):
            raise ValueError("概率不能为负")
        total = math.fsum(probabilities)
        if abs(total - 1.0) > tol:
            raise ValueError(f"概率和为 {total!r}，与 1 相差超过容差 {tol!r}")

        self._outcomes: tuple[Hashable, ...] = tuple(outcomes)
        self._probabilities: tuple[float, ...] = tuple(probabilities)
        self._by_outcome: dict[Hashable, float] = dict(zip(outcomes, probabilities, strict=True))

    @classmethod
    def uniform(cls, outcomes: Iterable[Hashable]) -> Ensemble:
        items = list(outcomes)
        if not items:
            raise ValueError("字母表不能为空")
        return cls(items, [1 / len(items)] * len(items))

    @classmethod
    def binary(cls, p: float) -> Ensemble:
        """$\\mathcal{A}_X=\\{0,1\\}$ 且 $P(x{=}1)=p$，其 `entropy()` 即 $H_2(p)$。"""
        if not 0.0 <= p <= 1.0:
            raise ValueError(f"p 必须落在 [0, 1]，收到 {p!r}")
        return cls([0, 1], [1.0 - p, p])

    @classmethod
    def zipf(cls, n_max: int = 12_367, c: float = 0.1) -> Ensemble:
        """Zipf 律 $p_n = c/n$，$n\\le n_{\\max}$（式 2.56）。

        默认的 $n_{\\max}$ 是倒着解出来让分布归一的：$0.1(\\ln 12367+\\gamma)=1.00000$。
        归一只到 $10^{-5}$ 量级，故放宽容差。
        """
        ranks = list(range(1, n_max + 1))
        return cls(ranks, [c / n for n in ranks], tol=1e-4)

    @property
    def outcomes(self) -> tuple[Hashable, ...]:
        return self._outcomes

    @property
    def probabilities(self) -> tuple[float, ...]:
        return self._probabilities

    def __len__(self) -> int:
        return len(self._outcomes)

    def probability(self, outcome: Hashable) -> float:
        """$P(x)$。字母表外的结果概率为 0。"""
        return self._by_outcome.get(outcome, 0.0)

    def shannon_information_content(self, outcome: Hashable) -> float:
        """$h(x)=\\log_2\\frac{1}{P(x)}$（式 2.34），单位 bit。

        零概率结果的信息量是 $+\\infty$。书页 32 那条 $0\\times\\log(1/0)\\equiv0$ 的约定
        管的是熵求和里的**乘积**，不是 $h$ 本身。
        """
        p = self.probability(outcome)
        if p == 0.0:
            return math.inf
        return math.log2(1.0 / p)

    def entropy(self) -> float:
        """$H(X)=\\sum_x P(x)\\log\\frac{1}{P(x)}$（式 2.35），单位 bit。

        直接按定义求和，不走 `expectation(shannon_information_content)` ——
        那条等式（「$H$ 是 $h$ 的期望」）是要被测试验证的命题，让实现依赖它
        就把它变成了同义反复。
        """
        return math.fsum(p * math.log2(1.0 / p) for p in self._probabilities if p > 0.0)

    def redundancy(self) -> float:
        """$1-H(X)/\\log|\\mathcal{A}_X|$（式 2.37）。"""
        bound = math.log2(len(self._outcomes))
        if bound == 0.0:
            return 0.0
        return 1.0 - self.entropy() / bound

    def expectation(self, f: Callable[[Hashable], float]) -> float:
        """$\\mathbb{E}[f(x)]=\\sum_x P(x)f(x)$（式 2.54）。

        $P(x)=0$ 的结果不参与求和，而且 **$f$ 在那里根本不求值**：期望只跑支撑集，
        而 $f$ 在零概率点常常无定义 —— $h(x)$ 发散、$1/P(x)$ 除零。先求值再乘以 0
        会把它们变成 `nan` 或直接抛异常，与式 (2.35) 里 $0\\times\\log(1/0)\\equiv0$
        的约定相悖。
        """
        return math.fsum(
            p * f(o) for o, p in zip(self._outcomes, self._probabilities, strict=True) if p > 0.0
        )

    def relative_entropy(self, other: Ensemble) -> float:
        """$D_{\\mathrm{KL}}(\\text{self}\\|\\text{other})$（式 2.45）。

        两个方向的零概率不对称，这不是实现选择而是定义本身：
        $Q(x)=0$ 而 $P(x)>0$ 时发散；反过来 $P(x)=0$ 时那一项按 $0\\log 0\\equiv0$ 不贡献。
        """
        if set(self._outcomes) != set(other._outcomes):
            raise ValueError("相对熵要求两个分布定义在同一个字母表上")
        terms = []
        for outcome, p in zip(self._outcomes, self._probabilities, strict=True):
            if p == 0.0:
                continue
            q = other.probability(outcome)
            if q == 0.0:
                return math.inf
            terms.append(p * math.log2(p / q))
        return math.fsum(terms)

    def decomposed_entropy(self, groups: Sequence[Sequence[Hashable]]) -> float:
        """按式 (2.44) 的右边分组重算熵：组间熵加上组内熵的加权平均。

        原文只写了两组，这里对任意组数成立 —— Example 2.13 用的就是三组。
        与 `entropy()` 必须逐位相等，可分解性写成代码就是这个断言。
        """
        flat = [o for g in groups for o in g]
        if len(flat) != len(set(flat)):
            raise ValueError("分组之间有重复的结果")
        if set(flat) != set(self._outcomes):
            raise ValueError("分组必须恰好覆盖字母表")

        weights = [math.fsum(self.probability(o) for o in g) for g in groups]
        across = math.fsum(w * math.log2(1.0 / w) for w in weights if w > 0.0)
        within = math.fsum(
            w * Ensemble(list(g), [self.probability(o) / w for o in g]).entropy()
            for g, w in zip(groups, weights, strict=True)
            if w > 0.0
        )
        return across + within
