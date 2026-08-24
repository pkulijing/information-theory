# 第 2 章 闭卷复述

> **本文件 100% 由人类手写，AI 不得代笔、不得润色、不得补小标题。**
> 写法：合上书，凭记忆用自己的话写。写不出来的地方直接留白或写「记不清」——
> 留白本身就是给第 3 步拷问的输入，比翻书补全有价值得多。
>
> **这是快照，不是修订稿。** 拷问之后只订正笔误（写错的字），不订正理解（想错的事）。
> 概念性错误的去处是 `INTERROGATION.md` 与根目录 `MISTAKES.md`。
>
> 各节「问题」段回答的是 [`PREVIEW.md`](PREVIEW.md) 里对应单元「读完该能回答的 N 个问题」，按序号一一对应。
> **闭的是书，不是预览。** `PREVIEW.md` 在裸读与写复述**全程摊开** —— 刹车点表读的时候要用，
> 问题编号写的时候要对。「快照、不修订」管的是不许**改**它，不是不许**看**它。
>
> 本章分三个单元（切分见 [`PLAN.md`](PLAN.md) §2），每个单元读完就在这里追加一节。
> **切分在单元 A 走完之后由五个改成了三个**：单元 B = 2.3 整节，单元 C = 2.4-2.7 四节。
> 已写好的 2.1 节不受影响。

## A 什么是概率

### 核心概念

- ensemble: $X\equiv(x, \mathcal{A}_{X}, \mathcal{P}_{X})$ 的三元组，$x$ 是一个随机变量（原文说的是随机变量的取值，但我更喜欢直接说 $x$ 是随机变量本身，我觉得这样更自然，也没有歧义），$\mathcal{A}_X$ 是它的可能取值的集合（值域？取值范围？我理解里是等价的，这里我尽可能用准确的定义），$\mathcal{P}_X$ 的元素与 $\mathcal{A}_X$ 一一对应: $P(x = a_i) = p_i$, $p_i$ 满足 $p_i \geq 0$ 且 $\sum_{a_i\in \mathcal{A}_X}p_i =1$. 这个定义本身比较清晰，但似乎只涵盖了离散随机变量的情况，连续变量需要变求和为积分，变概率为概率密度
- A 是 Alphabetic 的助记词，$\mathcal{A}_X$ 是 $x$ 的字母表
- joint ensemble 和 joint probability: $XY\equiv(xy, \mathcal{A}_X\mathcal{A}_Y, \mathcal{P}_{XY})$ 两个随机变量 $x\in\mathcal{A}_X=\{a_1,\cdots,a_I\},y\in\mathcal{A}_Y=\{b_1,\cdots,b_J\}$, $p_{ij}=P(x=a_i, y=b_j)$ 是 $xy$ 的 joint probability。注意 $xy$ 不一定是独立的，即 $P(x=a_i,y=b_j)=P(x=a_i)\cdot P(y=b_j)$ 不一定成立 
- marginal probability: 一个 joint ensemble 中，一个变量取某个值，另一个变量取任意值的概率，即 
$$P(x=a_i)=\sum_{y\in\mathcal{A}_Y}P(x=a_i, y), P(y=b_j)=\sum_{x\in\mathcal{A}_X}P(x, y=b_j)$$
- conditional probability: 一个 joint ensemble 中，在一个变量取某个值的条件下(前提是这个值能取到，即概率非0，否则条件概率无良好定义)，另一个变量取某个值的概率，即
$$P(x=a_i\mid y=b_j) = \frac{P(x=a_i, y=b_j)}{P(y=b_j)}, P(y=b_j)\neq 0$$
- product rule: $P(x,y) = P(x\mid y)P(y) = P(y\mid x)P(x)$ 即概率的 chain rule，由条件概率的定义直接可得。从这里开始作者强调了**假设** $\mathcal{H}$ 的重要性，每个公式里都加了个 $\mid \mathcal{H}$，强调概率是基于一定假设的。
- sum rule: 即边缘概率的定义 $P(x) = \sum_{y}P(x,y) = \sum_{y}P(x\mid y)P(y)$
- 贝叶斯定理: product rule 的直接推论
$$\boxed{
    P(y\mid x) = \frac{P(x\mid y)P(y)}{P(x)} =  \frac{P(x\mid y)P(y)}{\sum_{y'}P(x\mid y')P(y')}
}$$
- 独立变量: 当 $x,y$ 满足 $P(x,y)=P(x)P(y)$ 时，二者独立
- 讨论了概率的两种解释：独立重复试验的频率解释（存在哲学上的循环论证，不过分纠缠），以及与随机变量无关的 "degree of belief"，即概率的主观解释，或者说贝叶斯解释， 即基于已有**假设(Assumption)**做**推理(Inference)**时，相信某个命题成立的程度。
- Cox公理：注意是公理 Axiom 不是定理 Threorem: 概率有序（可比较大小）；命题与其反命题的概率具有相关性；条件概率的成立

### 问题

1. **White Knight 的典故要区分三样东西**

- 歌对应随机变量$x$，歌的名字对应随机变量的取值，歌的名字叫什么对应随机变量取到某个具体的值
- 分别对应$P(x), P(a_i), P(x=a_i)$ 这三种写法。严格来讲只有最后一个的语义是完整的，但不造成歧义的情况下前两者更简洁，大部分情况下（数学推导、证明和讨论中）我们写 $P(x)$ 即可

2. **ensemble 是个三元组，为什么需要三个分量？**

这个问题有点偏哲学思辨，我其实不是太喜欢。数学的讨论难道不是从定义 + 公理开始的吗（正如你在 Cox 公理讨论之前明确了你的 Notation）。这就像讨论 Not $x$ 为什么写作 $\overline{x}$ 一样无聊。

- 随机变量 $x$: 讨论的基础，单纯的概率表就是一个函数 $\{p\mid \mathcal{A}\rightarrow\mathcal{P}\}$，与事件发生 / 命题成立的"degree of belief"的关系就不存在了
- $\mathcal{P}_X$: 概率的取值，degree of belief 的量化表示，不明确的话无法做定量计算和比较
- $\mathcal{A}_X$: $x$的取值范围，不明确的话无法定量验证 Cox 公理是否成立

3. **Cox 公理要证的到底是什么命题？** 

我仍然不喜欢你的表述，公理是理论体系的基石，是讨论的前提和出发点，不是仅仅为了“证“一个东西。

这里我觉得有意思的是，我们通常会认为，$P(x) + P(\overline{x})=1$, $P(x,y)=P(x\mid y)P(y)$, $P(TRUE)=1, P(FALSE)=0$, $0\leq P(x)\leq 1$ 是概率理论的出发点 / 公理 / 基本假设，但这里作者告诉我们，前面几个公式只是一种数学表示，是定义，Cox 公理才是根源，我们完全可以在 $P(TRUE)=3.1415, P(FALSE)=2.7183$, 或 $P(x,y)=P(x\mid y)P(y)^2$ 的数学表示下发展出一套（奇怪的）概率理论，这种奇怪的概率表示与前述通行的概率表示之间只差一个变换。

4. **频率派与贝叶斯派的"大区别"（the big difference）是什么？**

就是本书书名的一个关键词: Inference 推理。频率解释更像是一个客观的描述，是脱离智能的客观存在的数学表示，而推理是智慧（或者说生命？如果认为智慧专属于人类的话）本身的行为。

## B 反向概率

### 核心概念

- generative model: 我认为生成模型才应该是第一个基础概念。指的是“给定一些参数，根据参数的值生成一些数据”类型的问题 $P(d\mid \boldsymbol{\theta})$. 
    - 问题用概率的形式表述，是因为给定参数生成的数据并不是固定的，参数通常只决定数据的概率分布，而非确定性地决定数据本身。
    - 参数 $\boldsymbol{\theta}$ 的概念比较广泛，在简单的概率问题中是问题本身的设定（用来抽取的袋子中不同颜色的小球的数量），在复杂的神经网络中是整个网络中的所有参数。
- forward probability: 在生成模型中，给定参数 $\boldsymbol{\theta}$，计算概率 $P(d\mid \boldsymbol{\theta})$
- inverse probability: 在生成模型中，根据实际观测到的数据（生成模型的输出），利用贝叶斯定理推断参数的概率 $P(\boldsymbol{\theta}\mid d)$
- 在生成模型的框架下审视贝叶斯定理：
$$
P(\boldsymbol{\theta}\mid D,\mathcal{H}) = \frac{P(D\mid \boldsymbol{\theta},\mathcal{H})P(\boldsymbol{\theta}\mid \mathcal{H})}{P(D\mid \mathcal{H})}
$$
    - $\mathcal{H}$: 问题设定，这个东西的必要性我还比较模糊，为什么作者一直在强调它？它到底包含什么（我的意思是，问题的设定难道不就是 $P(d\mid \theta)$ 这个公式本身么）
    - $P(\boldsymbol{\theta}\mid D,\mathcal{H})$: posterior probability 后验概率，知道数据后反求参数的概率
    - $P(D\mid \boldsymbol{\theta},\mathcal{H})$: likelihood，给定数据，参数的似然
    - $P(\boldsymbol{\theta}\mid \mathcal{H})$: prior 先验概率，对于参数分布的假设，常见的比如均匀分布、高斯分布等。与一个具体的猜测不同，是一个概率分布。
    - $P(D\mid \mathcal{H})$: evidence / marginal probability 边缘概率。归一化常数，正向求解就是对 $theta$ 的所有可能求和 / 积分，或者就不正向计算而是只计算分子然后归一化。很多时候只需要最大化后验概率，因此可以忽略；先验是均匀分布时，最大化后验概率进一步退化为最大化似然。
- 概率密度函数：连续场景下的概念，在一个区间上积分得到在这个区间的概率。
- 似然原理 likelihood principle: 针对一个生成模型 $P(d\mid \theta)$，在已经观测到输出 $d_1$ 的前提下，所有的推理和预测都只与似然 $P(d_1\mid \theta)$ 有关，或者说与其他输出（非$d_1$）的概率无关。

### 问题

1. 我不喜欢你的问法。二者的区别是，forward 是参数已知，求生成的数据的概率：知道选的是哪个袋子（因而知道有几个球，颜色是什么），求摸出某个颜色的概率；inverse 是观测到数据，求参数的概率：观测到摸出来的球的颜色，求选的是哪个袋子（决定了里面的球的数量和颜色）的概率。这不是什么分界线，是在生成模型的设定下很显著的正向和反向的区别。
2. 名字略。边缘化是对参数 $\theta$ 的边缘化，边缘概率对它做了求和 / 积分。
3. 似然是参数 $\theta$ 的函数，它对所有 $\theta$ 的求和 / 积分不是 1
4. 边缘化就是考虑到所有可能的参数值，涵盖了更多的可能性。而即便是最可能的单一可能性，其概率的绝对值也不一定很大，直接将其作为唯一的猜测输入到生成模型中，确实是一种更极端的做法。
5. 核心差异在于，$u$ 是一个随机变量，可以做重复实验，而 $f_H$ 只是一个参数，不能当做随机变量；另外一个显著的差异是 $u$ 是离散的，而 $f_H$ 是连续的。相似性在于，二者都是生成模型的输入参数，都不是观测的结果，而是需要从观测的结果反推。我不太理解你为什么说这里依赖 2.2 的东西。
6. 这是我需要你帮助的问题，我确实不理解。按照课本原文，作者的意思是从第二次开始预测就不一致了，我不理解。不管 $f_H$ 是多少、如何分布，第一次和第二次投掷都是独立重复事件啊，为什么会有区别？作者计算 $P(x_1=\text{head})$ 用了 $P(x_1=\text{head}\mid f_H)=f_H$，我不理解 $x_1$ 有什么特殊的。
7. 似然和边缘概率的计算，都只与观测到的结果 $d_1$ 有关，对于生成模型的输出不是 $d_1$ 的情况都可以完全忽略。

## C 熵，KL 散度，Jensen 不等式

### 核心概念 

- Shannon information content: $h(x) = \log_2\frac{1}{P(x)}$ 单个结果包含的信息量，以 bit 为单位
- entropy: 一个 ensemble 的熵 $H(X)=\sum_{x\in\mathcal{A}_X}P(x)\log\frac{1}{P(x)}$ 是 ensemble 的所有可能结果的 Shannon 信息量的期望。极大值是 $\log|\mathcal{A}_X|$, iff $x$ 是平均分布。
- joint entropy: 对于一个 joint ensemble $H(XY)=\sum_{xy\in\mathcal{A}_X\mathcal{A}_y}P(x,y)\log\frac{1}{P(x,y)}$。当$XY$ 独立时，$H(XY)=H(X)+H(Y)$
- 熵的分解：可以先把概率分成两组，计算这个二分的熵，再加上每一组内部的熵乘以组的概率
- 相对熵 / KL 散度：$D_{KL}(P\Vert Q)=\sum_xP(x)\log\frac{P(x)}{Q(x)}$
    - 非负，当且仅当 $P=Q$ 时为 0 (Gibbs不等式)
    - 不对称: $D_{KL}(P\Vert Q) \neq D_{KL}(Q\Vert P)$
- convex 笑脸 vs concave 皱眉: $f(\lambda x_1 + (1-\lambda)x_2)$ 与 $\lambda f(x_1) + (1-\lambda)f(x_2)$ 的关系，$\leq$ 为 convex 凸函数，$\geq$ 为 concave 凹函数
- Jensen 不等式: 对于 convex 函数，$E(f(x))\geq f(E(x))$ iff $x$ 为均匀分布时取等号
- concave 函数在不动点一定取极大值，反之不成立（偏导数可能无定义或极大值在边界上，不是不动点）

### 问题

1. **$h$ 与 $H$ 是什么关系？** $H$ 是 $h$ 的期望。

2. **表 2.9 里空格的 $h=2.4$、字母 j 的 $h=10.7$，相差四倍多；而 $H=4.1$。$H$ 明显偏向低的那一端，为什么？**
因为 h 高的概率低，在期望中权重低

3. **(2.36) 说熵在均匀分布时最大。在读到它的**那一刻**，它对你是什么身份 —— 已证明的定理，还是待证的断言？**
待证明。证明需要依赖 Jensen 不等式。

4. **可分解性 (2.43) 在说什么？** 
计算熵时，可以把一个 ensemble $X$ 的所有选项分组，得到一个新的（选项更少的）ensemble $X'$，每组又构成一个子 ensemble $X_m$。原始 ensemble 的熵等于 $X'$ 的熵，加上所有 $X_m$ 的熵的加权平均。熵的分解简化了熵的计算。

5. **$D_{\mathrm{KL}}(P\|Q)$ 里 $P$ 和 $Q$ 的地位怎么不对称？** 
- P 在分子上，按 P 的概率加权
- Q(x) = 0, P(x) > 0 时，KL 散度发散；反之 P=0，Q>0 时，这一项对 KL 散度的贡献为 0

6. **Jensen 不等式 (2.48) 对 $f$ 要求什么、对 $x$ 要求什么、取等号意味着什么？**
- 要求 f 是 convex 或 concave
- x 是一个随机变量，每个可能的取值 $x_i$ 对应一个概率 $P(x_i)$
- 取等号意味着随机变量 $x$ 的概率分布是均匀分布
