"""贝叶斯推断：从数据反推参数。

`DiscreteHypotheses` 走有限假设集（式 2.27-2.30），`BetaBernoulli` 走连续偏置参数
（式 2.32）。两者的共同论点是同一个：**边缘化**与**挑最可能的假设**给出不同的数。

零运行时依赖 —— beta 积分用 `math.lgamma`，不引 scipy。
"""
