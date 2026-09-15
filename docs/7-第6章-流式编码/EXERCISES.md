# 第 6 章 习题

> **第 4 步产物，与 `RESTATE.md` 分开**：那份是闭卷快照、不修订；这份是开卷的，可以翻书、可以反复改。
>
> **不要求誊抄全部推导**，每题只记三样：
>
> 1. **最终结果**（一行）
> 2. **关键转折** —— 推导里那个「想到了就通、想不到就卡住」的步骤
> 3. **与作者解答的差异** —— 哪里不一样、你认为为什么
>
> 纸上的推导拍照丢 `assets/`。AI 的判卷追加在每题下方的 `### 判卷` 小节。
>
> 本章 22 道题分三档（依据见 [`PLAN.md`](PLAN.md) §1）：
> **第一档 8 道 🐭 必做**；**第二档 11 道 ▷ 时间够就做、不做也不欠账**；第三档 3 道无标记本轮不做。
> 两档的题槽都已备好，下面按**做题顺序**排，不按题号。
> 分级求助放到第几级，就在该题里写一行 —— 换机器接续时对话记录不在，只有这里在。

## 习题在书里的位置

| 书里的位置 | 书页 | 题 | 什么时候做 |
| --- | --- | --- | --- |
| §6.2 正文内嵌 | 115 | **6.1** 🐭 | 单元 A，**读到就停** —— 下一段就把结论说了 |
| §6.2 正文内嵌 | 117 | 6.2 ▷ | 单元 A，读到就停 |
| §6.3 正文内嵌 | 118 | **6.3** 🐭 | 单元 A，读到就停 |
| §6.4 正文内嵌 | 119 | 6.4 ▷ | 单元 B，读到就停 |
| §6.4 正文内嵌 | 120 | 6.5 ▷ / 6.6 ▷ | 单元 B，读到就停 |
| **§6.7 Exercises** | 123-124 | **6.7** 🐭 / 6.8 ▷ / 6.9 ▷ / 6.10 ▷ / 6.11 / 6.12 / 6.13 ▷ | 两单元都读完之后 |
| **§6.8 Further exercises** | 124-127 | **6.14-6.18** 🐭 / 6.19 ▷ / 6.20 ▷ / 6.21 ▷ / 6.22 | 同上 |

解答区是 §6.9（书页 127-131），只有 9 道题有解答：6.1、6.3、6.5、6.6、6.8、6.12、6.13、6.14、6.22（6.22 的解答不在 §6.9，而在**第 7 章开头，书页 132**）。

**⚠️ §6.9 的起点与 Ex 6.21 / 6.22 的题干在同一页（书页 127）** —— 翻过去读这两道题时，
页面下半就是 Ex 6.1 的解答。读题时遮住下半页。

**第一档 8 道里有 5 道没有作者解答**（6.7、6.15、6.16、6.17、6.18）；第二档 11 道里有 7 道没有
（6.2、6.4、6.9、6.10、6.19、6.20、6.21；有解答的是 6.5、6.6、6.8、6.13）。这些题的 `### 判卷` 是 **AI 的独立推导**，
不是与作者解法的对照 —— 已在各题标题里标出。

**判卷约定（沿用 round 6）：Huffman 码不唯一**，只比对码长多重集与期望长度 $L$，不比对码字串。涉及 6.15 / 6.16。

---

# 第一档 · 必做（8 道老鼠）

## 单元 A 内嵌

## Ex 6.1 `[2]` 🐭 —— 终止一条消息的开销永不超过 2 bit（书页 115，解答 p.127）

> **题目**（书页 115）：Show that the overhead required to terminate a message is never more
> than 2 bits, relative to the ideal message length given the probabilistic model $\mathcal H$,
> $h(x\mid\mathcal H)=\log[1/P(x\mid\mathcal H)]$.
>
> 🔴 **本章剧透风险最高的一处**：紧接着的下一段就是
> *"This is an important result. Arithmetic coding is very nearly optimal. The message length
> is always within two bits of the Shannon information content of the entire source string…"*
> **读到题号立刻停。**

### 我的解答

在你的解释下，我大概理解知道题目的意思了。不确定以下的表述是否构成一个严肃的证明。

对于 $P(x)$，我们考虑两种情况：

1. 假如 $P(x)=2^{-L}$ 成立。 此时 $x$ 的概率对应 [0,1) 上是一个宽度为 $2^{-L}$ 的线段，而单位区间正好可以被分成 $2^{L}$ 个这样长的线段，每个对应一个 $L$ bit 的二进制数组，我们称之为 $L-$标准格子。此时最好的情况是 $x$ 对应的线段正好位于其中一个，则 $x$ 可以用 $L$ 个 bit 表示。更一般的情况下，线段跨过 $L-$标准格子的两个格子，且两侧至少有一侧长度大于 $2^{-(L+1)}$，也就是包含一个 $L+1$-标准格子。因此为了表示 $x$，必须多一个 bit，取到一个宽度为 $2^{L+1}$ 的区间。因此这种情况下需要的 bit 数量最多是 $\log\frac{1}{P(x)}+1$
2. 更一般的情况下，我们有 $L<\log\frac{1}{P(x)}<L+1$. 这时一般的情况是 $x$ 的区间横跨两个 $L+1$-标准格子，且两侧至少有一侧长度大于 $2^{-(L+2)}$，因此需要 $L+2$ 个 bit 表示 $x$。总之需要的 bit 数最多是 $L+2<\log\frac{1}{P(x)}+2$

综上，表示 $x$ 所需的 overhead 不会超过 2bits

**分级求助：只放到第 1 级（提示）。** 第 2 级（起手式）与第 3 级（完整解答）**未放出** —— 人类拿到方向后自证完成。

### 判卷

**结论成立，主干论证正确，是一个能站住的证明。** 两个 case 的划分是完整的（恰为 dyadic / 严格居中），
上界 $\le h(x\mid\mathcal H)+2$ 正确。而且比作者的解答更细：你把 dyadic 的情形单独拎出来，那里只要 $+1$。

下面三条是把它变成「严肃的证明」要补的。

#### ① 关键引理没写出来 —— 这是唯一实质性的缺口

你在两个 case 里各用了一次同一句话：

> 「这一侧长度 $\ge 2^{-(k+1)}$，也就是包含一个 $(k+1)$-标准格子。」

**这句话单独拿出来是假的。** 一条长度恰为 $2^{-(k+1)}$ 的线段一般**不**包含任何一个 $(k+1)$-格子 ——
除非它正好对齐，否则它自己就骑在两个格子的边界上。

它在你这里成立，靠的是一个你没说出来的前提：**这一侧是贴着分界点 $b$ 的**。而 $b$ 是 $2^{-k}$ 的整数倍，
于是对任何 $m\ge k$，$b=j\cdot 2^{m-k}\cdot 2^{-m}$ 也是 $2^{-m}$ 的整数倍 —— 粗层级的格点**自动**是细层级的格点。
所以 $[b,\;b+2^{-m})$ 与 $[b-2^{-m},\;b)$ 都是货真价实的 $m$-格子。

把它单独立成一句，整个证明就闭合了：

> **引理**：设 $b$ 是 $2^{-k}$ 的整数倍，区间 $[u,v)$ 含 $b$。若 $[b,v)$ 与 $[u,b)$ 之一的长度 $\ge 2^{-m}$（$m\ge k$），
> 则 $[u,v)$ 包含一整个 $m$-标准格子。

这条引理正是「二进制区间在 $[0,1)$ 上是**整齐铺排**的」这句话的兑现。整个题目的全部内容其实就是这一条；
你已经在用它了，只是没把它从「长度够」里分离出来。

#### ② case 1 的不等号该用 $\ge$，不是 $>$

case 1 里线段宽度恰为 $2^{-L}$，被 $b$ 切成 $a$ 与 $2^{-L}-a$。你写「两侧至少有一侧长度**大于** $2^{-(L+1)}$」——
当 $a$ 恰好等于 $2^{-(L+1)}$（正中间切开）时两侧都不大于它，这句话当场就假了。改成「**不小于**」即可；
由引理，$\ge 2^{-(L+1)}$ 已经够用，不需要严格大于。

case 2 不用改：那里 $w>2^{-(L+1)}$ 本来就是严格的，所以 $\max>2^{-(L+2)}$ 也严格成立。

#### ③ 「一般的情况」应为「最坏情况」

case 2 你写「一般的情况是 $x$ 的区间横跨两个 $(L+1)$-格子」。若它横跨三个或更多，就**直接含住**
一整个 $(L+1)$-格子，只要 $L+1$ 个 bit —— 那是**更好**的情况。你实际分析的是**最坏**情况，
而证一个上界恰恰只需要最坏情况。措辞一改，「一般情况之外还有没有漏的」这个疑点就没有了。

顺带补一句你没说、但证明需要的：case 2 里 $w>2^{-(L+1)}$ 保证了区间**至少含一个** $(L+1)$-格点
（长度严格超过格距的区间必然跨过一个格点），所以「横跨」本身是被保证的，不是假设。

**笔误**：case 1 末尾「取到一个宽度为 $2^{L+1}$ 的区间」应为 $2^{-(L+1)}$。

#### 与作者解答的差异（书页 127 末 - 128）

MacKay 不分 case，一步到位：最坏情况下可用的二进制区间**不小于 $P(x\mid\mathcal H)/4$**
（图 6.10 画的就是那个最难受的摆法），于是码长 $\le \log_2\frac1{P(x\mid\mathcal H)}+\log_2 4$，
比理想长度多两个 bit。

那个因子 4 就是你的「$L+2$」：由 $2^{-L}>P(x)$ 得 $2^{-(L+2)}>P(x)/4$，两者是同一件事的两种记法。
**你的版本信息更多** —— 作者的 $+2$ 是个够用就好的上界，你的 case 1 额外给出了 dyadic 情形只要 $+1$。

#### 一个可以顺手收掉的结论

把两个 case 合起来，overhead 其实**严格小于** 2 bit：

- case 1：overhead 为 0（对齐）或 1（横跨）；
- case 2：$L<\log_2\frac1{P(x)}$ 严格成立，故 overhead $=(L+2)-\log_2\frac1{P(x)}<2$，
  且当 $P(x)\to 2^{-L}$（从下方）时趋于 2。

所以 2 是**确界而非最大值**。作者的 "never more than 2 bits" 没说错，只是没把这点余量点出来。

#### 形式化

上面三条（藏起来的引理、不等号边界、未声明的量词）不是这一题的偶发问题 ——
人类指出这是跨章反复出现的同一个卡点：「理解了意思，写不出严格证明」。
四条机械工序与本题的形式化范本见 **[`NOTES-形式化.md`](NOTES-形式化.md)**，往后各章通用。
## Ex 6.3 `[2]` 🐭 —— 两种生成稀疏随机比特的方法各耗多少随机比特（书页 118，解答 p.128）

> **题目**（书页 118）：Compare the following two techniques for generating random symbols
> from a nonuniform distribution $\{p_0,p_1\}=\{0.99,0.01\}$:
>
> (a) The standard method: use a standard random number generator to generate an integer
> between 1 and $2^{32}$. Rescale the integer to $(0,1)$. Test whether this uniformly
> distributed random variable is less than 0.99, and emit a 0 or 1 accordingly.
>
> (b) Arithmetic coding using the correct model, fed with standard random bits.
>
> Roughly how many random bits will each method use to generate a thousand samples from
> this sparse distribution?

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 -->


## 章末（§6.7 / §6.8）

## Ex 6.7 `[2]` 🐭 —— 为「长 N 重 K」的比特串设计算术码（书页 123，**无作者解答**）

> **题目**（书页 123）：Describe an arithmetic coding algorithm to encode random bit strings
> of length $N$ and weight $K$ (i.e., $K$ ones and $N-K$ zeroes) where $N$ and $K$ are given.
>
> For the case $N=5$, $K=2$, show in detail the intervals corresponding to all source
> substrings of lengths 1–5.
>
> ⚠️ 第二问要求**手写出全部区间**。这是 MacKay 自己安排的手算题（本章 `C` 题 0 道），
> 手算就是交付物本身，不存在「用代码代替」这个选项。

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 · 无作者解答，AI 独立推导 -->


## Ex 6.14 `[3]` 🐭 —— N 维高斯的典型集是一层薄壳（书页 124，解答 p.130）

> **题目**（书页 124-125）：Consider a Gaussian distribution in $N$ dimensions,
> $$P(\mathbf x)=\frac{1}{(2\pi\sigma^2)^{N/2}}\exp\left(-\frac{\sum_n x_n^2}{2\sigma^2}\right).$$
> Define the radius of a point $\mathbf x$ to be $r=\left(\sum_n x_n^2\right)^{1/2}$.
> Estimate the mean and variance of the square of the radius, $r^2=\sum_n x_n^2$.
>
> （可用积分 $\int \mathrm dx\,\frac{1}{(2\pi\sigma^2)^{1/2}}x^4\exp\left(-\frac{x^2}{2\sigma^2}\right)=3\sigma^4$，
> 但作者说不用它也该估得出来。）
>
> Assuming that $N$ is large, show that nearly all the probability of a Gaussian is contained
> in a thin shell of radius $\sqrt N\sigma$. Find the thickness of the shell.
>
> Evaluate the probability density at a point in that thin shell and at the origin
> $\mathbf x=\mathbf 0$ and compare. Use the case $N=1000$ as an example.
>
> Notice that nearly all the probability mass is located in a different part of the space from
> the region of highest probability density.
>
> 📌 这道题用的是**第 4 章**典型集的语言，不是本章的算术编码。

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 -->


## Ex 6.15 `[2]` 🐭 —— 10 符号系综的最优符号码（书页 125，**无作者解答**）

> **题目**（书页 125）：Explain what is meant by an optimal binary symbol code.
> Find an optimal binary symbol code for the ensemble:
> $$\mathcal A=\{a,b,c,d,e,f,g,h,i,j\},\quad
> \mathcal P=\left\{\tfrac{1}{100},\tfrac{2}{100},\tfrac{4}{100},\tfrac{5}{100},\tfrac{6}{100},
> \tfrac{8}{100},\tfrac{9}{100},\tfrac{10}{100},\tfrac{25}{100},\tfrac{30}{100}\right\},$$
> and compute the expected length of the code.

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 · 无作者解答，AI 独立推导；只比对码长多重集与 L -->


## Ex 6.16 `[2]` 🐭 —— 两次独立抽样的联合系综（书页 125，**无作者解答**）

> **题目**（书页 125）：A string $y=x_1x_2$ consists of two independent samples from an
> ensemble $X:\mathcal A_X=\{a,b,c\}$; $\mathcal P_X=\left\{\tfrac{1}{10},\tfrac{3}{10},\tfrac{6}{10}\right\}$.
>
> What is the entropy of $y$? Construct an optimal binary symbol code for the string $y$,
> and find its expected length.

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 · 无作者解答，AI 独立推导；只比对码长多重集与 L -->


## Ex 6.17 `[2]` 🐭 —— 算术编码后长度的均值与标准差（书页 125，**无作者解答**）

> **题目**（书页 125）：Strings of $N$ independent samples from an ensemble with
> $\mathcal P=\{0.1,0.9\}$ are compressed using an arithmetic code that is matched to that
> ensemble. Estimate the mean and standard deviation of the compressed strings' lengths for
> the case $N=1000$. $[H_2(0.1)\simeq 0.47]$

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 · 无作者解答，AI 独立推导 -->


## Ex 6.18 `[3]` 🐭 —— 符号传输时间不等时的最优分布（书页 125-126，**无作者解答**）

> **题目**（书页 125-126）：*Source coding with variable-length symbols.*
>
> > In the chapters on source coding, we assumed that we were encoding into a binary alphabet
> > $\{0,1\}$ in which both symbols should be used with equal frequency. In this question we
> > explore how the encoding alphabet should be used if the symbols take different times to transmit.
>
> A poverty-stricken student communicates for free with a friend using a telephone by selecting
> an integer $n\in\{1,2,3\dots\}$, making the friend's phone ring $n$ times, then hanging up in
> the middle of the $n$th ring. … We aim to maximize the rate of information transfer, per unit time.
>
> Assume that the time taken to transmit a number of rings $n$ and to redial is $l_n$ seconds.
> Consider a probability distribution over $n$, $\{p_n\}$. Defining
> $L(\mathbf p)=\sum_n p_nl_n$ (6.15) and $H(\mathbf p)=\sum_n p_n\log_2\frac1{p_n}$ (6.16),
>
> - show that for the average information rate per second to be maximized, the symbols must be
>   used with probabilities of the form $p_n=\frac1Z 2^{-\beta l_n}$ (6.17),
>   where $Z=\sum_n 2^{-\beta l_n}$ and $\beta$ satisfies $\beta=\frac{H(\mathbf p)}{L(\mathbf p)}$ (6.18);
> - show that (6.17, 6.18) imply that $\beta$ must be set such that $\log Z=0$ (6.19);
> - assuming $l_n=n$ seconds (6.20), find the optimal distribution $\mathbf p$ and show that the
>   maximal information rate is **1 bit per second**;
> - compare with the rate achieved if $\mathbf p=(1/2,1/2,0,0,\dots)$;
> - discuss the relationship between (6.17, 6.19) and the **Kraft inequality**;
> - how might a random binary source be efficiently encoded into a sequence $n_1n_2n_3\dots$?
>
> ⚠️ 本章最重的一道：`[3]`、六问、无作者解答。卡住时走分级求助，**放到第几级写在下面**。

### 我的解答

<!-- 写在这里 -->

### 判卷

<!-- AI 填 · 无作者解答，AI 独立推导 -->


---

# 第二档 · ▷（11 道，时间够就做）

> **不做也不算欠账。** 做了就在对应题槽写；跳过就留空，收尾时不当遗留问题记。

## Ex 6.2 `[3]` ▷ —— 三种压缩方法的期望消息长度对比（书页 117-118，无作者解答）

> **题目**（书页 117）：Compare the expected message length when an ASCII file is compressed by
> the following three methods. **Huffman-with-header**（读全文统计频率、传码长、再传文件）;
> **Arithmetic code using the Laplace model** (6.11); **Arithmetic code using a Dirichlet model**
> (6.12)，$\alpha$ 取 0.01 之类的小数。
> Take care that the header of your Huffman message is self-delimiting. Special cases worth
> considering are (a) short files with just a few hundred characters; (b) large files in which
> some characters are never used.

### 我的解答

<!-- 写在这里 -->


## Ex 6.4 `[2]` ▷ —— 唯一可译码必然让某些串变长（书页 119，无作者解答）

> **题目**（书页 119）：Prove that any uniquely decodeable code from $\{0,1\}^+$ to $\{0,1\}^+$
> necessarily makes some strings longer if it makes some strings shorter.

### 我的解答

<!-- 写在这里 -->


## Ex 6.5 `[2]` ▷ —— 用基本 LZ 编码（书页 120，解答 p.128）

> **题目**（书页 120）：Encode the string `000000000000100000000000` using the basic
> Lempel–Ziv algorithm described above.

### 我的解答

<!-- 写在这里 -->


## Ex 6.6 `[2]` ▷ —— 用基本 LZ 解码（书页 120，解答 p.128）

> **题目**（书页 120）：Decode the string `00101011101100100100011010101000011`
> that was encoded using the basic Lempel–Ziv algorithm.

### 我的解答

<!-- 写在这里 -->


## Ex 6.8 `[2]` ▷ —— 从 N 个里选 K 个要多少比特（书页 123-124，解答 p.128）

> **题目**（书页 123）：How many bits are needed to specify a selection of $K$ objects from
> $N$ objects? ($N$ and $K$ are assumed to be known and the selection of $K$ objects is
> unordered.) How might such a selection be made at random without being wasteful of random bits?

### 我的解答

<!-- 写在这里 -->


## Ex 6.9 `[2]` ▷ —— 三符号块的最优码 + 1000 样本的压缩长度（书页 124，无作者解答）

> **题目**（书页 124）：A binary source $X$ emits i.i.d. symbols with $\{f_0,f_1\}$, $f_1=0.01$.
> Find an optimal uniquely-decodeable symbol code for a string $x=x_1x_2x_3$ of three successive
> samples. Estimate (to one decimal place) the factor by which the expected length of this optimal
> code is greater than the entropy of the three-bit string $x$. $[H_2(0.01)\simeq 0.08]$
> An arithmetic code is used to compress a string of 1000 samples from $X$. Estimate the mean and
> standard deviation of the length of the compressed file.

### 我的解答

<!-- 写在这里 -->


## Ex 6.10 `[2]` ▷ —— 用算术编码生成给定密度的随机比特串（书页 124，无作者解答）

> **题目**（书页 124）：Describe an arithmetic coding algorithm to generate random bit strings of
> length $N$ with density $f$ (i.e., each bit has probability $f$ of being a one) where $N$ is given.

### 我的解答

<!-- 写在这里 -->


## Ex 6.13 `[3]` ▷ —— LZ 压不好的低熵源（书页 124，解答 p.128）

> **题目**（书页 124）：Give examples of simple sources that have low entropy but would not be
> compressed well by the Lempel–Ziv algorithm.

### 我的解答

<!-- 写在这里 -->


## Ex 6.19 `[1]` ▷ —— 洗一副牌要多少比特（书页 126，无作者解答）

> **题目**（书页 126）：How many bits does it take to shuffle a pack of cards?

### 我的解答

<!-- 写在这里 -->


## Ex 6.20 `[2]` ▷ —— 桥牌叫牌能传多少信息（书页 126，无作者解答）

> **题目**（书页 126）：In the card game Bridge, the four players receive 13 cards each from the
> deck of 52 and start each game by looking at their own hand and bidding. The legal bids are, in
> ascending order 1♣, 1♦, 1♥, 1♠, 1NT, 2♣, … 7♥, 7♠, 7NT, and successive bids must follow this
> order. (Neglect the 'double' bid.)
>
> (a) After the cards have been dealt, how many bits are needed for North to convey to South what
> her hand is?
> (b) Assuming that E and W do not bid at all, what is the maximum total information that N and S
> can convey to each other while bidding? Assume that N starts the bidding, and that once either
> N or S stops bidding, the bidding stops.

### 我的解答

<!-- 写在这里 -->


## Ex 6.21 `[2]` ▷ —— 微波炉键盘（书页 127，无作者解答）

> **题目**（书页 127）：'arabic' 微波炉有 11 个键（0-9 与 ⏎），'roman' 微波炉只有 5 个键
> M(10 min) / C(1 min) / X(10 s) / I(1 s) / ⏎。1:23 在 arabic 下是 `123⏎`，在 roman 下是 `CXXIII⏎`。
> 两个键盘各定义了一个把 0:01–59:59 共 3599 个时间映到符号串的码。
>
> (a) 哪些时间能用两三个符号打出来？ (b) 两个码完备吗？给出详细论证。
> (c) 各举一个「这个码四个符号能打、另一个不能」的时间。 (d) 讨论两个码各自最匹配什么隐式概率分布。
> (e) 编一个真实用户可能有的时间分布，粗算两个码的期望符号数与最大符号数。 (f) 设计一个更高效的编码。
>
> ⚠️ 这道题的题干与 §6.9 Solutions 的起点同页（书页 127），读题时遮住页面下半。

### 我的解答

<!-- 写在这里 -->
