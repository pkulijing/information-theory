# 第 1 章 闭卷复述

> **本文件 100% 由人类手写，AI 不得代笔、不得润色、不得补小标题。**
> 写法：合上书，凭记忆用自己的话写。写不出来的地方直接留白或写「记不清」——
> 留白本身就是给第 3 步拷问的输入，比翻书补全有价值得多。
>
> **这是快照，不是修订稿。** 拷问之后只订正笔误（写错的字），不订正理解（想错的事）。
> 概念性错误的去处是 `INTERROGATION.md` 与根目录 `MISTAKES.md`。
>
> 各节「问题」段回答的是 [`PREVIEW.md`](PREVIEW.md) 里对应单元「读完该能回答的 N 个问题」，按序号一一对应。

## 1.1 问题陈述

### 核心概念

1. Noisy Channel: 能够传递信息、但无法保证完美传递的通道。
    - 从二进制的视角，就是输入一个二进制流，输出一个二进制流，二者之间会有区别，这一区别就是所谓噪音(Noise)
    - 噪音并不是错误，是 channel 的固有属性，如模拟电话线路受到的电磁扰动，磁盘单位因外界影响或自身属性不可避免的 bit 反转等
    - 两个比较有意思的例子是 DNA 复制和磁盘。尤其是磁盘，他自己的读写构成了信息的传递，并不一定是从 A 到 B
2. binary symmetric channel: bit 错误的可能性是一个固定值，与 bit 本身是 0 或 1 无关。
$$
\begin{align}
p(\text{out}=0 | \text{in} = 0) &= p(\text{out}=1 | \text{in} = 1) = 1-f \\
p(\text{out}=1 | \text{in} = 0) &= p(\text{out}=0 | \text{in} = 1) = f
\end{align}
$$
3. 降低噪音影响的两种路径：
- Physical Solution: 提升 channel 的物理防御，通过降低噪音属性提升 Channel 的传输准确率。
- System Solution：不动 channel 本身，设计一个编解码系统，在不完美的通道上做出尽可能接近完美的通信
4. 我更倾向于先解释几个信息实体
- $s$: 需要传递的信息的二进制流本身，通过 channel 的 bit 数的极小值
- $t$: 发送方通过 channel 传递出的二进制流，`len(t) >= len(s)`，通过多传递一些 bit 来尽可能纠错
- $r$: 接收方通过 channel 接收到的二进制流. 这里似乎有个作者没讲清楚的假设：作者隐含地认为 `len(r) = len(t) = len(noise)`，但实际 channel 的问题可能是会丢掉几个 bit吧。
- $\hat{s}$: 通过 $r$ 解析出的信息，长度等于 `len(s)`
- encoder：编解码系统中的编码系统，将 $s$ 编码为 $t$
- decoder: 编解码系统中的解码系统，将 $r$ 解码为  $\hat{s}$
5. 以上研究对象涉及的两个理论
- Information Theory: 编解码机制的理论上限，我们能做到什么程度，encoder / decoder 系统的上限在哪
- Coding Theory: 编解码机制的设计实现，如何接近 encoder / decoder 的理论上限

### 几个问题

1. 他说需要 $10^{-15}$，也就是一千万亿次中只错一次，这如果要基于一个 10 次就错一次的 channel 实现，确实绝望。而 70 年后的今天，实际上更绝望了，因为硬盘变大了，要求又高了一个数量级。1T 的硬盘（不算很大），10 年不出错:
$$ 1024 \times 10^9 \times 8 \times 10 \times 365 =  3\times 10^{16}$$

2. 物理方案的成本高，并且会越来越高，任何领域长尾问题的解决都是困难而高成本的，从99% 提升到 99.9% 可能比 90% 到 99% 更难。
3. 见上。

### 押注

我们肯定是能做到 $10^{-15}$ 的，因为我们有硬盘用，哈哈。成本是可控的，性能也是有保障的。这让这门课更加 exciting 了。我预期传递一个 bit 需要的 bit 不会超过两个，也就是最多一倍的冗余信息。

## 1.2 编解码机制举例: R_3

### 核心概念

1. $R_3$: 把每一个 bit 传三次，收到时每三个 bit 投票决定解析成 0 还是 1. 我其实觉得作者这里有点矛盾了，$R_N$ 不就是一种 retransmission 么，只是穿插着按 bit 重传，不是整个 $s$ 重传。

2. 噪声向量 $n$: $n=r-t$ 你说得对，$n$ 是需要被估计的。

3. 投票解码：很符合直觉，传了 N 次，哪个多解析成哪个。读 $R_3$ 的证明时有种奇怪的感觉，每一步的数学推理我都看懂了，但到最后突然想问：你在干什么？就是作者说的 "explaining the obvious". 这个看似显然的数学推理，其实是个严谨的最大似然证明，我甚至觉得我自己想不到怎么做这个“证明“。

4. 贝叶斯定理：定理我知道，但理解不深刻，还要多学习。我不去翻数学书了，用我自己的记号。核心是**后验概率**正比于**先验概率 x 似然**
- o: observation，我们观察到的现象，比如 “电脑风扇异响“
- r: reason，现象背后可能的原因 / 假设，比如 “风扇坏了“，并列的还可能有“CPU 占用率高“，“散热器坏了“
- 定理: $P(r|o) = \frac{P(o|r)P(r)}{P(o)}$
- 先验概率: $P(r)$，我们认为 r 在普遍情况下发生的概率，“这个风扇在当前寿命下坏了的可能性“
- 似然：$P(o|r)$ “风扇坏了时发生异响的“
- 边缘似然：$P(o)$ 归一化常数
- 后验概率: $P(r|o)$，观察到现象 o 后，得出原因 r 成立的可能性。“现在听到电脑风扇有异响，有多大可能是风扇坏了“

5. Likelihood ratio: 投票解码的证明中，决定 $\hat{s}$ 中的一个 bit 是 0 还是 1 的判据是二者似然 (likelihood) 的比值。比如
$$
\begin{aligned}
P(r=000|s=0) &= P(r=0|t=0)^3 = (1-f)^3 \\
P(r=000|s=1) &= P(r=0|t=1)^3 = f^3
\end{aligned}
$$
定义 $\gamma=\frac{1-f}{f} > 1$，则
$$\frac{P(r=000|s=1)}{P(r=000|s=0)} = \gamma^{-3} < 1$$
因而我们认为 $\hat{s} = 0$。这里的符号可能不太规范，我这里分析的都是一个 bit，你理解就行。

6. rate: 表征信息传输的效率，有效信息 bit 数 / 传输使用的 bit 数，对于 $R_N$ 就是 $1/N$. 这里又让我想到了你反复提醒我的压缩了，如果我先压缩，再多用几个 bit 传输压缩后的二进制流，那我计算 rate 的时候到底要不要考虑压缩？

7. $p_b$ 我还不太理解你想说什么，难道 $p_b$ 后面会是个深刻的定义吗？这里似乎简单的代表我们弄错的概率。顺便，1.3 的第一问我都不知道该怎么回答，这不是一件很显然的事情吗，怎么 "show"？

### 问题

1. 第一个假设是关于先验：一个 bit 是 0 或 1 的先验概率是相同的。第二个假设是关于 binary symmetric channel 的关键参数 f，假设它小于 0.5，也就是出错的概率 < 正确的概率
2. 代价是多传了 3 倍的数据，也就是 rate  从 1 下降到 1/3. 要存 1G 的数据，就需要 3G 的硬盘。
3. 我算出来的是 65，在作者给的低精度的 68（放弃高阶项） 和高精度的60（考虑一个高阶项）之间，因为我在放弃高阶项时，用了跟他不同的方法，你可以理解为我用了极限的思想，考虑 $n\rightarrow\infty$ 时会发生什么。这效率远低于我考虑的 rate = 1/2，其实就说明 $R_N$ 实在不是一个好的 code. 我没觉得我押错了，$R_N$ 显然是个 hello world

### 习题

两道习题我都直接写在纸上了，就不再打一遍了，除了上面提到的，我的近似方式跟作者不太一样，导致得出了并不完全一致的近似解，没有什么别的问题。

### 反思

结合你的反馈：
1. 独立性这点很重要，用统计学的语言说，就是把每个 bit 发生 noise 看成是独立事件，所以概率才能直接相乘，你批评得对。
2. 那个`P(1) = 0.99, P(0) = 0.01`的非均匀延伸很有意思，让我意识到了我对这个证明思路的误解。作者求的是1 和 0 后验概率的比值，而不是似然的比值，只是因为做了先验均匀的假设，才退化成了似然比值。所以我说这个证明是基于最大似然，是错误的，这个证明就是在比较后验概率。在你说的情况下，似然：
$$
\begin{aligned}
P(r=001|s=0) &= P(r=0|t=0)^2\cdot P(r=1|t=0)  = f(1-f)^2 \\
P(r=001|s=1) &= P(r=0|t=1)^2\cdot P(r=1|t=1)  = f^2(1-f)
\end{aligned}
$$
但后验概率之比：
$$
\frac{P(s=1|r=001)}{P(s=0|r=001)} = \frac{0.99f^2(1-f)}{0.01f(1-f)^2} = \frac{99}{\gamma}
$$
之前由于分母大于 1，结果显然小于 1，所以我们倾向于 s=0；但现在多了个巨大的分子，整体结果就大于 1 了，所以即便收到 001，我们也倾向于 1，再也不是多数投票了
3. $f>0.5$ 的思考也有意思。如果f=0.9，那我们就根本不会用这个编码，直接把它的编码反过来，不就变成了一个 f=0.1 的 channel 了吗。所以 f 大不代表糟糕，f越接近 0.5，这个 code 才越糟糕：0.5 就成随机猜测了。

## 1.3 编码举例：Hamming Code H(7,4)

### 核心概念

1. block code: 将 s 转为 t 的 encoder。K 是 s 的长度，N 是 t 的长度，显然 N > K，因为我们要通过冗余比特辅助解码。
2. linear block code: 冗余的 N-K 个 bit 是 s 的线性函数，这几个 bit 称为 parity check bits （极性检查 bit）
3. Hamming Code: K=4, N=7, 填入三个两两相交的圆中，原始的四个 bit 都是共享的（1，2，4 两两共享，3 被三个原共享），5，6，7 分别由一个圆独享。
4. codeword: t 的可能值的字典，由于后三个 bit 是从前 4 个算出来的，所以可能的 codeword 一共 16 个。你提到的至少差 3 位很有意思，我想了一下，是因为原始的 4 个 bit 都被至少两个圆共享，所以前四位中只要有一个 bit 不一致，就会造成至少两个（3 会 造成 3 个）parity check bit 不一致，从而至少有 3 个不一致。
5. generator matrix：将圆的表示矩阵化。我能看懂含义，但暂时不太清楚这样做的必要性。（我线性代数学得一般）
6. syndrome: 正确的 codeword，一个圆里的数加起来一定是偶数（二进制就是 0），即 parity 是 even。r 违反 parity check 的方式叫做 syndrome。Again 我能理解  parity check matrix 的数学，但不太理解矩阵化的必要性。
7. syndrome decoding: 通过翻转 bit 修复syndrome。Again 我不太理解矩阵化的必要性。另外这里有一个我不明白的地方：Maximum likelihood decoder 为什么是 maximum likelihood 的？
8. 现在明白了，$p_B$ 就是解码出的原始 bit （不包括 parity check bits）不完全与原始值相等（有错误）的概率，$p_b$ 就是单个 bit 出错的平均概率。后者更小，因为只要有一个 bit 出错就会对前者有贡献，而后者关注的是某一个具体的 bit。
9. BCH codes: 只在图里提了名字

### 问题

1. 压缩成了 16 个，正是四个 bit 本来可能的组合数。8:1 的压缩比，我不是太确认你在这里问“丢掉了什么”的意思，确实丢掉了一些不符合 parity check 规则的 bit 组合，但那 3 个 parity check bit 本来就是我们加进来的呀，我们的目标本来就是传递前 4 个 bit，信息并没有丢失。

2. 不能，全 0 syndrome 不代表没有 noise，只是不可能只有1 个 bit 错误的 noise。实际上有很多种组合是 0 syndrome 但包含错误，参见习题 1.7。这道题我答对了，但答对的方式似乎跟作者不太一样，有一些更深层次的东西我没有理解。

3. pb < pB，使用 H(7,4) 编码时，单个 bit 出错的可能性是小于整个编码包含错误（即 4 个 bit 中错至少 1 个）的可能性的。对于 R3 二者相等是因为 R3 的每段编码只传递一个 bit。

## 1.4 总结

### 习题梳理与复盘

这部分是我在做完 1.10/11/12 三道题后才写的。先 好好写点 Latex，推一下这些我终于搞清楚的数学：

Eq 1.25 引入的 **Linear Code** 的概念

$$
\mathbf{t}_{[N,1]} = \mathbf{G}^{\mathsf{T}}_{[N,K]}\mathbf{s}_{[K,1]}
$$

是普适的，不只对 Hamming Code 成立。我们把 $\mathbf{G}^{\mathsf{T}}$ 写成组合模式

$$
\mathbf{G}^{\mathsf{T}}_{[N,K]} = \begin{bmatrix}
\mathbf{I}_{[K,K]}  \\
\mathbf{P}_{[N-K, K]}
\end{bmatrix}
$$

对应的 **parity check matrix**

$$
\mathbf{H}_{[N-K, N]} = \begin{bmatrix}
\mathbf{P}_{[N-K, K]} & \mathbf{I}_{[N-K, N-K]}
\end{bmatrix}
$$

相应 **syndrome vertor**

$$
\mathbf{z}_{[N-K,1]} = \mathbf{H}_{[N-K, N]}\mathbf{r}_{[N,1]} = \mathbf{H}_{[N-K, N]}\left(\mathbf{t}_{[N,1]} + \mathbf{n}_{[N,1]})\right)
$$

与 Ex 1.4一样，我们可以得出

$$
\begin{aligned}
\mathbf{H}_{[N-K,N]}\mathbf{t}_{[N,1]} &= \mathbf{H}_{[N-K,N]}\mathbf{G}^{\mathsf{T}}_{[N,K]}\mathbf{s}_{[K,1]} \\
&= \begin{bmatrix}
\mathbf{P}_{[N-K, K]} & \mathbf{I}_{[N-K, N-K]}
\end{bmatrix}

\begin{bmatrix}
\mathbf{I}_{[K,K]}  \\
\mathbf{P}_{[N-K, K]}
\end{bmatrix}

\mathbf{s}_{[K,1]} \\

&= (\mathbf{P} + \mathbf{P})_{{[N-K, K]}}\mathbf{s}_{[K,1]} \\
&= \mathbf{0}_{[N-K,1]}
\end{aligned}
$$

因此得到

$$
\mathbf{z}_{[N-K,1]} = \mathbf{H}_{[N-K,N]}\mathbf{n}_{[N,1]}
$$

以上所有结论都是对于任意 Linear Code 成立，不局限于 Hamming Code. 

线性码的定义决定了任意两个码字之和一定也是码字，因为

$$
\mathbf{t}_1=\mathbf{G}^{\mathsf{T}}\mathbf{s}_1,\mathbf{t}_2=\mathbf{G}^{\mathsf{T}}\mathbf{s}_2\Rightarrow \left(\mathbf{t}_1+\mathbf{t}_2\right) = \mathbf{G}^{\mathsf{T}}\left(\mathbf{s}_1+\mathbf{s}_2\right)
$$

因此线性码 $(N,K)$ 的所有码字构成 $(0,1)^N$ 空间的一个**子空间**. 子空间的元素与 $(0,1)^K$ 的元素一一对应。子空间中任意两个元素的**距离**也是该子空间的成员，因此任意两个码字之间的最小距离等于非 0 码字的最小重量：

$$
\left|\mathbf{t}_1-\mathbf{t}_2\right|_{\min} = \min_{\mathbf{t}\neq\mathbf{0}}\left|\mathbf{t}\right|
$$

对于任意编码（不局限于线性码），只要满足 

$$\left|\mathbf{t}_1-\mathbf{t}_2\right|_{\min}\geq 2w+1$$

就能得出结论，$w$位及以下的错误都能被这一编码纠正，因为$(0,1)^N$中以两个码字为中心、半径为$w$的球互不相交，任何包含$w$位及以下的错误的$r$都能被正确归并到码子上。

对于线性码，上述规律简化为 
$$\min_{\mathbf{t}\neq \mathbf{0}}\left|\mathbf{t}\right| >= 2w+1$$

对于 Hamming Code (7,4)，$\min_{\mathbf{t}\neq \mathbf{0}}\left|\mathbf{t}\right|=3$，因此 1 位的noise一定可以被纠正。推而广之，Hamming Code 的要求就是能纠正 1 位的noise，我们回到 $z$ 与 $n$ 的关系

$$
\mathbf{z}_{[N-K,1]} = \mathbf{H}_{[N-K,N]}\mathbf{n}_{[N,1]}
$$

对于每个1位的noise
$$
\mathbf{n}^{(i)}_{[N,1]}=\begin{bmatrix}
\underbrace{\begin{matrix}0 & \cdots & 0\end{matrix}}_{i个} & 1 & 
\underbrace{\begin{matrix}0 & \cdots & 0\end{matrix}}_{N-i-1个}
\end{bmatrix}^{\mathsf{T}}, i=\{0,1,\cdots,N-1\}
$$
相应的 syndrome $\mathbf{z}$ 就是 $\mathbf{H}$ 的第 $i$ 列，这些 $\mathbf{z}$ 必须非 0 且互不相等，则 $N$ 和 $K$ 必须满足

$$N \leq \text{Count}\lbrack(0,1)^{N-K}\rbrack-1=2^{N-K}-1$$

令 $N-K=M$，我们就得到了 Hamming Code: 
$$H_M=\left(2^M-1,2^M-1-M\right)$$
如 $H_3=(7,4)$, $H_6 = (63, 57)$.

### 问题

最后再来总结原书 1.3 直接给出的结论（后续章节证明）

$$
C(f) = 1-H_2(f) = 1 - \left[ f\log_2\frac{1}{f} + (1-f)\log_2\frac{1}{1-f} \right]
$$

对于 $f=0.1$，作者给出 $C\approx 0.53$.

1. 毫无疑问，$C$ 是 channel 的性质，对于 binary symmetric channel，它由 $f$ 唯一确定。
2. 被推翻了：对于 $f=0.1$，我们理论上可以在比 0.53 稍小（无限小）的 Rate 下达到任意小的 error
3. 可行，极限值是 1/0.53 < 2.

信息论给出了 Rate 的上限 / 天花板，但（令人振奋地）指出 error (p_B) 可以是无限小的。