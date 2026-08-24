# NOTES · 长度偏倚与换测度

> 跨章回查用。起点是 Ex 2.35(e)（`EXERCISES.md`）与 `MISTAKES.md` 里那条
> 「把『两个分布不同』当成解释」。人类自己概括出的那句
> **「区别在于均匀采样是对谁均匀」** 就是这套理论的核心，本篇把它接到标准术语上。

## 1. 一般形式：加权分布（weighted distribution）

$$\tilde P(x)=\frac{w(x)\,P(x)}{\mathbb E_P[w]}$$

$w$ 是权重函数；$w(x)=x$ 的特例叫 **size-biased / length-biased distribution**。

Fisher (1934) 为处理 ascertainment bias 先用起来，Rao (1965) 统一成理论
（*On discrete distributions arising out of methods of ascertainment*，Sankhyā A 27: 311–324），
通称 weighted distributions；Patil & Rao (1978) 专门处理 length-biased / size-biased sampling。

## 2. 最严谨的讲法：Radon–Nikodym 导数

$$\frac{d\tilde P}{dP}(x)=\frac{w(x)}{\mathbb E_P[w]}$$

**「对谁均匀」的差别，正式写出来就是一个 R–N 导数。**

**接回本书**：KL 散度的定义正是 R–N 导数的对数期望

$$D_{\mathrm{KL}}(P\|Q)=\mathbb E_P\!\left[\log\frac{dP}{dQ}\right]$$

**Ex 2.26**（证 $D_{\mathrm{KL}}\ge0$，书页 37，解答 p.44）量的就是**换错测度要付多少代价**。
另见 §29.2 Importance sampling（书页 361）—— 那一整节是这件事的显式工程版本。

## 3. 一句话生成全部例子：容器 / 物品的关联结构

设**容器**集合 $C$、**物品**集合 $I$，每个物品属于唯一容器，容器 $c$ 装 $w(c)$ 个物品。

- 对**容器**均匀：$P(c)=1/|C|$
- 对**物品**均匀、再问它在哪个容器：$\tilde P(c)=\dfrac{w(c)}{\sum_{c'}w(c')}=\dfrac{w(c)P(c)}{\mathbb E_P[w]}$

| 例子 | 容器 | 物品 | 权重 $w$ | 对容器均匀 | 对物品均匀 |
| --- | --- | --- | --- | --- | --- |
| 班级 | 班 | 学生 | 班人数 | 校方：总人数 ÷ 班数 | 学生：我班多少人 |
| 公交（书页 46） | 班次（间隔） | 乘客 | 该间隔积攒的乘客 | 司机：1/3 超载 | 乘客：2/3 在超载车上 |
| 骰子（Ex 2.35） | 两个六之间的间隔 | 时刻 | 间隔长度 $r$ | (a) $=6$ | (d) $=11$ |
| 社交网络 | 人 | 半边（friendship 的一端） | 度数 | 平均好友数 | friendship paradox |

**要收紧的半句**：「乘客视角 = 对时间均匀采样」**只在乘客按均匀速率到达时成立** ——
MacKay 显式假设了（书页 46：*"passengers turn up at bus-stops at a uniform rate"*）。
权重本来是「该间隔积攒的乘客数」，是均匀到达才让它退化成间隔长度；有早高峰的话
偏倚方向照旧、倍数不同。班级那条与骰子那条不需要这个补丁。

> **补丁的位置值得单记：偏倚的「存在」只需要挑法与被测量相关；
> 偏倚的「大小」才要靠权重的具体形式。**

## 4. 偏差量：$\mu+\sigma^2/\mu$

$$\mathbb E[\tilde X]=\frac{\mathbb E[X^2]}{\mathbb E[X]}=\mu+\frac{\sigma^2}{\mu}\ \ge\ \mu$$

由 $\mathbb E[X^2]\ge(\mathbb E X)^2$（Cauchy–Schwarz / Jensen）保证，**取等当且仅当 $\sigma^2=0$**。
所以：**越参差，偏得越多；完全整齐则无偏**。这正是 Clockville 检验（$\sigma^2=0\Rightarrow6+0/6=6$）。

## 5. 更新理论的术语与那个「多出来的 $r$」

- $A$ = 往回到最近一次事件 —— **backward recurrence time / age**（Ex 2.35(c)）
- $R$ = 往后到下一次事件 —— **forward recurrence time / residual life**（Ex 2.35(b)）
- $A+R$ 那个间隔 —— **the renewal interval containing $t$**（Ex 2.35(d)）
- 现象名 —— **inspection paradox** / waiting-time paradox

落点在间隔内均匀 $\Rightarrow$ 联合分布只依赖于 $a+r$：

$$P(A=a,\,R=r)=\frac{P(L=a+r-1)}{\mu}
\qquad\Longrightarrow\qquad
P(A+R-1=\ell)=\frac{\ell\,P(L=\ell)}{\mu}$$

（$-1$ 是 Ex 2.35 那条半开区间约定，同一件事。）

**$\ell$ 就是「长为 $\ell$ 的间隔里有 $\ell$ 个位置可落」——
MacKay 边注那个 $r$ 因子不是解析技巧，是在数格子。**
已对几何情形逐项验证（$a,r$ 各跑到 60）成立。

## 6. 「往前往后独立」是无记忆性的特权，不是一般规律

$P(A=a,R=r)=P(L=a+r-1)/\mu$ 能分解成 $g(a)h(r)$，
**当且仅当 $P(L=\cdot)$ 是几何分布（连续情形：指数分布）**
—— 取对数即 Cauchy 函数方程 $\log f(a+r)=\log g(a)+\log h(r)$，可测解只有指数族。

**书里现成的反例是 Clockville**：公交严格 6 分钟一班，$A$ 均匀落在 $1..6$，
而 $R=7-A$ —— **完全相关，一点都不独立**，$\mathbb E[A]=\mathbb E[R]=3.5$
（连续版即 MacKay 书页 39 说的 3 分钟）。

所以 Ex 2.35 里「往前往后是两个独立几何分布」这个论证成立，
**纯粹因为骰子恰好无记忆** —— 它是现象，不是原因。

## 参考

- Rao (1965), *On discrete distributions arising out of methods of ascertainment*, Sankhyā A 27: 311–324
  · [Springer 重刊页](https://link.springer.com/chapter/10.1007/978-1-4613-8560-8_24)
- Patil & Rao (1978), *Weighted distributions and size-biased sampling*
  · [Semantic Scholar](https://www.semanticscholar.org/paper/Weighted-distributions-and-size-biased-sampling-to-Patil-Rao/ce8f8f28265868a2333f081f890caa04ef9456b5)
- Whitt, *The Inspection Paradox; the Residual Lifetime, the Age*, Columbia IEOR 6711
  · [lect1011.pdf](http://www.columbia.edu/~ww2040/6711F12/lect1011.pdf)
- Sigman, *Introduction to Renewal Theory II*, Columbia
  · [stochastic-I-RT-II.pdf](https://www.columbia.edu/~ks20/stochastic-I/stochastic-I-RT-II.pdf)
