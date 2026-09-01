# 第 5 章 习题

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
> 本章做 **16 道**（选题依据见 `PLAN.md` §1）：第一档 6 道 🐭 + 第二档 10 道 ▷。
> 第三档的 **5.16、5.23 决定不做**（不是「还没做」）；若中途加做，在该题标题里注明「加做」。
> 下面按**做题顺序**排，不按题号。
> 分级求助放到第几级，就在该题里写一行 —— 换机器接续时对话记录不在，只有这里在。

## 习题在书里的位置

| 书里的位置 | 书页 | 题 | 什么时候做 |
| --- | --- | --- | --- |
| §5.1 正文内嵌 | 93 | **5.8** 🐭 | 单元 A，读到就停 |
| §5.2 正文内嵌 | 95 | **5.14** ▷ | 单元 A，读到就停 —— **做完再翻书页 97**，那页第一段的 codeword supermarket 图示就是解法核心 |
| §5.5 正文内嵌 | 99 | 5.16 | **本轮不做** |
| **§5.8 Exercises** | 102-104 | 5.19-5.33 | 单元 B 读完 §5.6 之后 |

解答区是 §5.9（书页 104-108）。

**⚠️ §5.9 的起点与 Ex 5.31 / 5.32 / 5.33 的题干在同一页（书页 104）** —— 翻过去读题时，
页面下半就是 Ex 5.8 与 Ex 5.14 的解答。读题时遮住下半页。

**本轮 16 道题里有 7 道没有作者解答**（5.19 / 5.20 / 5.24 / 5.25 / 5.28 / 5.29 / 5.30，
占 44%）。这些题的 `### 判卷` 是 **AI 的独立推导**，不是与作者解法的对照 —— 已在各题标题里标出。

**另一条贯穿本章的判卷约定：Huffman 码不唯一。** 书页 99 原文 —— *"If at any point there is
more than one way of selecting the two least probable symbols then the choice may be made in
any manner – the expected length of the code will not depend on the choice."* 所以判卷
**只比对码长多重集与期望长度 $L$**，不比对码字串。涉及 5.21 / 5.22 / 5.26 / 5.27。

---

# 单元 A（书页 90-97）

## Ex 5.8 `[1]` 🐭 —— $C_2=\{1,101\}$ 是不是唯一可译（书页 93，解答 p.104）

> **题目**（书页 93）：Is $C_2$ uniquely decodeable?
>
> 上下文：$C_2=\{1,101\}$，书页 93 的 Example 5.5 刚说过它**不是**前缀码（`1` 是 `101` 的前缀）。

### 我的解答

是。存在唯一的 decode 方法：一旦出现 0，一定是 101 的一部分，将101 去掉后剩余的就是 1。

### 判卷

**全对，与作者同构。** 书页 104 的解答：

> "Yes, $C_2=\{1,101\}$ is uniquely decodeable, even though it is not a prefix code, because no
> two different strings can map onto the same string; **only the codeword $c(a_2)=101$ contains
> the symbol 0.**"

作者的落点（「只有 $101$ 含 $0$」）与你的落点（「一旦出现 $0$，一定是 $101$ 的一部分」）是同一句话。

补一句让论证闭合的话：每个 $0$ 只能坐在某个 $101$ 的**正中间**，所以 $0$ 的位置一出现，
那个 $101$ 占哪三位就完全定死了（前一位、后一位都不能另作他用）；把所有 $101$ 挖掉，
剩下的每个 $1$ 只能是码字 $1$。**没有留下任何可选的地方，这就是唯一性。**

顺带：这道题和 $C_6$ 唯一可译（书页 94）用的是同一种手法——**找一个稀有符号（这里是 $0$），
让它把断点钉死**。



## Ex 5.14 `[3]` ▷ —— Kraft ⇒ 存在前缀码（书页 95，解答 p.104）

> **题目**（书页 95）：Prove the result stated above, that for any set of codeword lengths
> $\{l_i\}$ satisfying the Kraft inequality, there is a prefix code having those lengths.
>
> ⚠️ **做完这题再翻到书页 97** —— 那页第一段（"A pictorial view of the Kraft inequality may
> help you solve this exercise."）就是作者给的解法核心图示。

### 我的解答

这道题目的几何直觉是很显然的，只是描述为严谨的“证明“比较困难。

我们构造一棵由二进制数（除 root 节点外）组成的二叉树，第 $l$ 层的所有数都是 $l$-bit 的二进制数，如下图所示。这颗二叉树的第 $l$ 层最多有 $2^l$ 个节点（对应从 0 到 $2^l-1$ 这 $2^l$ 个二进制数）。这棵二叉树的所有叶子节点显然构成一个 prefix code。

![图片](assets/binarytree.jpg)

对于第 $l$ 层的一个节点 $N_l$，我们定义它的权重 $W(N_l)$ 如下：
- 如果 $N_l$ 是叶子节点，则 $W(N_l)=2^{-l}$
- 如果 $N_l$ 不是叶子节点，有一个子节点 $N_{l+1}$，则 $W(N_l)=W(N_{l+1})$
- 如果 $N_l$ 不是叶子节点，有两个子节点 $N_{l+1}^l$ 和 $N_{l+1}^r$，则 $W(N_l)=W(N_{l+1}^l) + W(N_{l+1}^r)$

则这颗二叉树上的任意节点都满足 $W(N_l)\leq 2^{-l}$，作为特殊情况，$W(\text{root})\leq 1$，$W(0)\leq 2^{-1}$，$W(100)\leq 2^{-3}$，等等。这可以通过逆向的归纳法证明，即从 $l_{\max}$ 层(一定是叶子节点)出发，推导 $l_{\max}-1$ 层的权重，逐步向第 0 层归纳。任意一个节点的权重，都来自以它为 root 的子树的所有叶子节点的贡献。

回到题目，由于 $\{l_i\}$ 满足 Kraft 不等式，即

$$
\sum_{i=1}^I2^{-l_i}=\sum_{l=1}^{l_{\max}}A_l2^{-l}\leq 1
$$

这里要证明的结论就是，每组满足 Kraft 不等式的 $\{l_i\}$ 一定对应着一棵这样的二叉树，从而可以用这棵二叉树的叶子节点作为压缩的 prefix code。

从 $l=1$ 开始考虑，
- 如果 $A_1=2$，则对于 $l\geq 2$ 一定有 $A_l=0$，对应的二叉树就是只有 2 个第一层的叶子节点。
- 如果 $A_1=1$，我们取 0 为叶子节点，从 Kraft 不等式得到 $\sum_{l=2}^{l_{\max}}A_l2^{-l}\leq\frac{1}{2}$，即从第二层开始的叶子节点的权重之和 $\leq 1/2$，正好可以全部放到 1 的子树下。
- 如果 $A_1=0$，则 0 和 1 都不是叶子节点，两个权重 $\leq 1/2$ 的子树分别构造即可。

到这里，我觉得几何直觉已经很清晰了。但我仍然不太满意，这并不构成一个严肃的证明，你有什么建议？

**分级求助：已放到第 1 级（提示）。** 起手式与完整解答尚未放出。

### 判卷（第一轮：诊断 + 第 1 级提示，未给解答）

你的不满意是对的，而且**症结比「写得不够严谨」更具体：你证明的是反方向。**

#### 诊断一：权重引理证的是 $\text{树}\Rightarrow\text{Kraft}$，不是题目要的那一半

你定义 $W$、并证出「任意节点满足 $W(N_l)\le 2^{-l}$，特例 $W(\text{root})\le 1$」。这个引理**本身是对的**
（对任意二叉树，$\sum_{\text{叶子}}2^{-\text{深度}}\le 1$，取等当且仅当每个内部节点都有两个子节点）。

但它的前提是**树已经在那儿了、叶子已经指定好了**。它说的是：给我一棵树，我告诉你它的叶深满足 Kraft。
而题目要的是反过来：**给我一组满足 Kraft 的 $\{l_i\}$，造出那棵树。** 你手上那个引理，是这句话的逆命题。

顺带一提，你证的这个方向不是白证的——它正是**前缀码版本的 McMillan** （前缀码 ⇒ Kraft）。
书页 95 那个 $S^N\le l_{\max}N$ 的证明做的是更强的版本（唯一可译 ⇒ Kraft），不要求是前缀码。

#### 诊断二：$A_1$ 的三分情况分析里，最难的那一步被跳过了

- $A_1=2$：对，预算当场花光，$l\ge2$ 必须全空
- $A_1=1$：你说「剩下的权重 $\le 1/2$，正好可以全部放到 1 的子树下」—— **这一句就是归纳假设本身**，
  你在用还没建立的结论。要合法，得先把命题写成一个**可归纳的形式**（带缩放：深度整体平移 1、预算减半）
- $A_1=0$：「两个权重 $\le 1/2$ 的子树分别构造即可」—— **这一步不成立**。总权重 $\le1$ 并不自动
  意味着这组码长能被**划分**成两堆、每堆 $\le 1/2$；「能划分」是要证的东西，不是显然的。
  举个体感例子：码长 $\{2,2,2\}$，$\sum 2^{-l_i}=3/4\le1$，$A_1=0$，你必须把三个长度 2 分到两棵子树里，
  而每棵子树在自己的坐标系下只装得下 2 个 —— $2{+}1$ 恰好可行，但「恰好可行」需要理由

**真正的难点全被这一句吃掉了。** 你说「几何直觉很清晰、只是描述成严谨证明比较困难」——
不完全是。困难不在措辞，在于**按层做情况分析这个组织方式**本身会把难点推给一个隐含的划分假设。

#### 第 1 级提示（方向，不给结论）

> **别按层分情况，改成按顺序做一次构造。**
> 想一想：如果你不是「先决定第 1 层、再递归」，而是**把这 $I$ 个码字按码长从小到大排好，
> 一个一个地占位置**，那么整个证明就只剩一个待回答的问题 ——
> **「已经放好前 $i$ 个之后，为什么第 $i{+}1$ 个一定还有位置可放」。**
> 你的权重语言不用扔，换个记账方式就能用上：不去证「每个节点的权重有上界」，
> 而是记录**已经花掉了多少预算**。

（书页 97 第一段的 codeword supermarket 图示，作者说它 "may help you solve this exercise" ——
如果你当时是先做题后翻页，现在可以回去看那一段，它给的正是这个方向。）

想清楚了就把新证明写在下面；还不通再来要**第 2 级（起手式）**，我只给开头两行，不给全证。

### 判卷（第二轮：作者的题解算不算证明）

**你的判断成立。书页 104-105 那段是一个完整的证明思路，但不是一个完整的证明。** 原文：

> "This is readily proved by thinking of the codewords illustrated in figure 5.8 as being in a
> 'codeword supermarket', with size indicating cost. We imagine purchasing codewords one at a
> time, **starting from the shortest codewords** (i.e., the biggest purchases), using the budget
> shown at the right of figure 5.8. We start at one side of the codeword supermarket, say the
> top, and purchase the first codeword of the required length. We advance down the supermarket a
> distance $2^{-l}$, and purchase the next codeword of the next required length, and so forth.
> **Because the codeword lengths are getting longer, and the corresponding intervals are getting
> shorter, we can always buy an adjacent codeword to the latest purchase**, so there is no wasting
> of the budget. Thus at the $I$th codeword we have advanced a distance $\sum_{i=1}^{I}2^{-l_i}$
> down the supermarket; if $\sum_i 2^{-l_i}\le1$, we will have purchased all the codewords
> without running out of budget."

**两处被当成显然的东西，都没证：**

| # | 他写的 | 实际断言的是什么 | 证了吗 |
| - | - | - | - |
| 1 | "we can always buy an **adjacent** codeword to the latest purchase" | 走到位置 $s_{i-1}=\sum_{j<i}2^{-l_j}$ 时，从这里开始、宽 $2^{-l_i}$ 的那一段**恰好是一个合法码字所占的格子**（不能横跨两个格子）。这要求 $s_{i-1}$ 是 $2^{-l_i}$ 的**整数倍** | ❌ 只给了理由（"lengths are getting longer, intervals are getting shorter"），没写成命题、没证 |
| 2 | 全段默认「买到的码字互不为前缀」 | **码字 $u$ 是 $v$ 的前缀 ⟺ $v$ 的区间含于 $u$ 的区间**。所以「区间两两不交 ⇒ 前缀码」 | ❌ 整段没提。最接近的是书页 97 那句 "to the right of any selected codeword, there are no other selected codewords – because prefix codes correspond to trees"，而那是在**描述已知的前缀码**，不是在证明这里造出来的东西是前缀码 |

**第 1 处正是你自己卡住的那一处。** 你在 $A_1=0$ 那一支写「两个权重 $\le1/2$ 的子树分别构造即可」，
被吃掉的难点是「凭什么划得开」；MacKay 的写法把同一个难点换了个位置藏起来 ——
排好序之后它不再是「怎么划分」，而是「**下一格为什么正好对齐**」。**同一个坑，两种埋法。**

区别在于：你那种埋法（按层分情况）里，难点是真的难；他那种埋法（按长度排序后顺序占位）里，
难点塌成一行算术。**这就是「按什么顺序做」值那么多钱的地方**，也是第 1 级提示指的方向。

顺带：他的证明里**你那个权重引理用不上**。排序 + 顺序占位之后，需要的不是「每个节点权重有上界」，
只需要「已经花掉多少」这个累加量 $s_i$。

#### 第 2 级（起手式）—— 只给开头，不给全证

把 $\{l_i\}$ **从小到大排序**：$l_1\le l_2\le\cdots\le l_I$。令

$$s_0=0,\qquad s_i=\sum_{j=1}^{i}2^{-l_j}.$$

把第 $i$ 个码字定义为区间 $[s_{i-1},\,s_i)$（宽度恰是 $2^{-l_i}$），再把 $[0,1)$ 里的二进小数与
0/1 串按通常的方式对应起来。

**到这里，整道题只剩下两个待证的命题**：

> **(A) 对齐**：$s_{i-1}$ 是 $2^{-l_i}$ 的整数倍。（有了它，$[s_{i-1},s_i)$ 才真是某个长度 $l_i$ 的码字所占的那一格。）
>
> **(B) 无前缀**：一个码字是另一个的前缀，当且仅当后者的区间含于前者的区间。（有了它，区间两两不交就直接给出前缀码。）

预算 $\sum_i2^{-l_i}\le1$ 保证 $s_I\le1$，即所有区间都塞得进 $[0,1)$ —— 这一步不用另证。

**(A) 的证明只用到「排序」这一个条件，两行之内能写完；(B) 是二进制表示的一条直接事实。**
两条都写出来，这道题就是一个严肃的证明了。

要**第 3 级（完整解答）**再说，我把 (A)(B) 都写出来。

#### 一处记号提醒（与本题的对错无关）

你把 $\sum_i 2^{-l_i}$ 改写成 $\sum_{l=1}^{l_{\max}}A_l2^{-l}$，这里的 $A_l$ 是「**码长为 $l$ 的码字个数**」。
而书页 95 那个 Kraft 证明里的 $A_l$ 是「**编码长度为 $l$ 的源串 $x$ 的个数**」（那里 $x\in\mathcal{A}_X^N$）。
同一个字母，两个不同的对象。回头再读那个证明时留意一下，别串了。



---

# 单元 B（书页 97-101）

## Ex 5.19 `[2]` ▷ —— 判定唯一可译（书页 102，**无作者解答**）

> **题目**（书页 102）：Is the code $\{00, 11, 0101, 111, 1010, 100100, 0110\}$ uniquely decodeable?

### 我的解答

$2^{-2}\times 2 + 2^{-3} + 2^{-4} \times 3 + 2^{-6}= 53/64 < 1$

因此满足 Kraft 不等式,是唯一可解的。

### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.20 `[2]` ▷ —— 三元码的唯一可译（书页 102，**无作者解答**）

> **题目**（书页 102）：Is the ternary code $\{00, 012, 0110, 0112, 100, 201, 212, 22\}$
> uniquely decodeable?

### 我的解答

三元码有自己的 Kraft 不等式，证明同理。

$3^{-2}\times 2 + 3^{-3}\times 4 + 3^{-4}\times 2=32/81<1$

因此是唯一可解的。

### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.21 `[3]` 🐭 —— 给 $X^2$ / $X^3$ / $X^4$ 造 Huffman 码（书页 102，解答 p.106）

> **题目**（书页 102）：Make Huffman codes for $X^2$, $X^3$ and $X^4$ where
> $\mathcal{A}_X=\{0,1\}$ and $\mathcal{P}_X=\{0.9,0.1\}$. Compute their expected lengths and
> compare them with the entropies $H(X^2)$, $H(X^3)$ and $H(X^4)$.
> Repeat this exercise for $X^2$ and $X^4$ where $\mathcal{P}_X=\{0.6,0.4\}$.
>
> **本章工作量最大的一道**：两个分布、五个码，其中 $X^4$ 是 16 个符号的树、要建两次。
> **先手建，再用第 5 步的代码核对** —— 代码不得先于手算（`PLAN.md` §4 末尾的硬约束）。

### 我的解答

**$P_X=\{0.9,0.1\}$**

| | 码长多重集 | $L$ | $H(X^N)$ | $L/N$ |
| - | - | - | - | - |
| $X^2$ | | | | |
| $X^3$ | | | | |
| $X^4$ | | | | |

**$P_X=\{0.6,0.4\}$**

| | 码长多重集 | $L$ | $H(X^N)$ | $L/N$ |
| - | - | - | - | - |
| $X^2$ | | | | |
| $X^4$ | | | | |

### 判卷



## Ex 5.22 `[2]` 🐭 —— 两个码长不同的最优码（书页 102，解答 p.106）

> **题目**（书页 102）：Find a probability distribution $\{p_1,p_2,p_3,p_4\}$ such that there
> are two optimal codes that assign different lengths $\{l_i\}$ to the four symbols.

### 我的解答



### 判卷



## Ex 5.24 `[1]` ▷ —— 二十个问题怎么玩到最优（书页 103，**无作者解答**）

> **题目**（书页 103）：Write a short essay discussing how to play the game of twenty questions
> optimally. [In twenty questions, one player thinks of an object, and the other player has to
> guess the object using as few binary questions as possible, preferably fewer than twenty.]

### 我的解答



### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.25 `[2]` ▷ —— $p_i$ 都是 2 的整数次幂时可取到熵（书页 103，**无作者解答**）

> **题目**（书页 103）：Show that, if each probability $p_i$ is equal to an integer power of 2
> then there exists a source code whose expected length equals the entropy.

### 我的解答



### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.26 `[2]` ▷ —— 让 $L-H$ 尽可能大（书页 103，解答 p.106）

> **题目**（书页 103）：Make ensembles for which the difference between the entropy and the
> expected length of the Huffman code is as big as possible.

### 我的解答



### 判卷



## Ex 5.27 `[2]` ▷ —— 11 个等概率符号（书页 103，解答 p.106）

> **题目**（书页 103）：A source $X$ has an alphabet of eleven characters
> $\{a,b,c,d,e,f,g,h,i,j,k\}$, all of which have equal probability, $1/11$.
> Find an optimal uniquely decodeable symbol code for this source. How much greater is the
> expected length of this optimal code than the entropy of $X$?

### 我的解答



### 判卷



## Ex 5.28 `[2]` ▷ —— $I$ 个等概率符号的超出量上界（书页 103，**无作者解答**）

> **题目**（书页 103）：Consider the optimal symbol code for an ensemble $X$ with alphabet size
> $I$ from which all symbols have identical probability $p=1/I$. $I$ is not a power of 2.
> Show that the fraction $f^+$ of the $I$ symbols that are assigned codelengths equal to
> $l^+\equiv\lceil\log_2 I\rceil$ satisfies
> $$f^+ = 2 - \frac{2^{l^+}}{I}$$
> and that the expected length of the optimal symbol code is
> $$L = l^+ - 1 + f^+.$$
> By differentiating the excess length $\Delta L\equiv L-H(X)$ with respect to $I$, show that
> the excess length is bounded by
> $$\Delta L \le 1 - \frac{\ln(\ln 2)}{\ln 2} - \frac{1}{\ln 2} = 0.086.$$

### 我的解答



### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.29 `[2]` 🐭 —— 稀疏二值源怎么压（书页 103，**无作者解答**）

> **题目**（书页 103）：Consider a sparse binary source with $\mathcal{P}_X=\{0.99,0.01\}$.
> Discuss how Huffman codes could be used to compress this source efficiently.
> Estimate how many codewords your proposed solutions require.
>
> 上下文：书页 101 §5.6 讨论 extra bit 时点名了这道题（"See exercise 5.29 (p.103)."）。

### 我的解答



### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.30 `[2]` ▷ —— 下毒的玻璃杯（书页 103-104，**无作者解答**）

> **题目**（书页 103-104，Scientific American 1975）：桌上排着若干只装了部分液体的杯子，
> 其中恰有一只有毒。实验室可以化验每只杯子里的液体，但化验费时费钱，所以希望通过**同时化验
> 若干只杯子的混合样本**来把化验次数降到最少。数学教授数了数杯子，笑着说：
>
> > "Pick any glass you want, Commissioner. We'll test it first." —— "But won't that waste a
> > test?" —— "No, it's part of the best procedure. We can test one glass first. It doesn't
> > matter which one."
>
> 杯子总数在 100 到 200 之间。**问：确切是多少只？**
>
> 接着（书页 104）：Solve this puzzle and then explain why the professor was in fact wrong and
> the commissioner was right. What is in fact the optimal procedure for identifying the one
> poisoned glass? What is the expected waste relative to this optimum if one followed the
> professor's strategy? Explain the relationship to symbol coding.
>
> **注意这题有四问**：确切数目 / 教授为什么错 / 真正的最优流程 / 按教授的策略平均浪费多少，
> 外加一问「与符号码的关系」。

### 我的解答



### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.31 `[2]` 🐭 —— 随机抽一个比特，它是 1 的概率（书页 104，解答 p.106）

> **题目**（书页 104）：Assume that a sequence of symbols from the ensemble $X$ introduced at
> the beginning of this chapter is compressed using the code $C_3$. Imagine picking one bit at
> random from the binary encoded sequence $c=c(x_1)c(x_2)c(x_3)\ldots$. What is the probability
> that this bit is a 1?
>
> 上下文：$\mathcal{P}_X=\{1/2,1/4,1/8,1/8\}$，$C_3=\{0,10,110,111\}$（页边重印了这张表）。

### 我的解答



### 判卷



## Ex 5.32 `[2]` ▷ —— $q$ 元 Huffman（书页 104，解答 p.107）

> **题目**（书页 104）：How should the binary Huffman encoding scheme be modified to make
> optimal symbol codes in an encoding alphabet with $q$ symbols? (Also known as 'radix $q$'.)

### 我的解答



### 判卷



## Ex 5.33 `[3]` 🐭 —— 混合码（metacode）是不完备的（书页 104，解答 p.108）

> **上下文**（书页 104，"Mixture codes" 小节）：It is a tempting idea to construct a 'metacode'
> from several symbol codes that assign different-length codewords to the alternative symbols,
> then switch from one code to another, choosing whichever assigns the shortest codeword to the
> current symbol. Clearly we cannot do this for free. If one wishes to choose between two codes,
> then it is necessary to lengthen the message in a way that indicates which of the two codes is
> being used. If we indicate this choice by a single leading bit, it will be found that the
> resulting code is suboptimal because it is incomplete (that is, it fails the Kraft equality).
>
> **题目**（书页 104）：Prove that this metacode is incomplete, and explain why this combined
> code is suboptimal.

### 我的解答



### 判卷
