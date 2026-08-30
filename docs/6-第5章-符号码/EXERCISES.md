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

## 例子自算（单元 A）

> 这一段收的是**书里印着但没编号**的自算点，来自 `PLAN.md` §2 刹车点表的 #2 / #3 / #4。
> 不必写推导，写下你合上书时的答案即可。

**（1）四个码的期望长度**（书页 93，Example 5.10-5.13）。系综是 $\mathcal{A}_X=\{a,b,c,d\}$、$\mathcal{P}_X=\{1/2,1/4,1/8,1/8\}$。
页边表格给了码字，把 $L(C,X)=\sum_i p_i l_i$ 自己算出来再看正文：

| 码 | 码字 | 我算的 $L$ | 书上的 $L$ |
| - | - | - | - |
| $C_3$ | $\{0,10,110,111\}$ | | |
| $C_4$ | $\{00,01,10,11\}$ | | |
| $C_5$ | $\{0,1,00,11\}$ | | |
| $C_6$ | $\{0,01,011,111\}$ | | |

**（2）$C_6$ 是不是唯一可译的？**（书页 94 上段）作者原话 "If you think that it might not be
uniquely decodeable, try to prove it so by finding a pair of strings $x$ and $y$ that have the
same encoding." —— **答案就在下方四行内，读到这句就停。**

（写你的判断与理由）

**（3）§5.2 的两个反问**（书页 94）。两问的答案都在紧接的下一句：

- 若一个码全部由长度为 3 的码字构成，最多能有几个码字而仍保持唯一可译？
- 若码里含一个长度为 1 的码字 `0`，其余码字都是长度 3，最多能有几个长度 3 的码字？

（写你的答案）

## Ex 5.8 `[1]` 🐭 —— $C_2=\{1,101\}$ 是不是唯一可译（书页 93，解答 p.104）

> **题目**（书页 93）：Is $C_2$ uniquely decodeable?
>
> 上下文：$C_2=\{1,101\}$，书页 93 的 Example 5.5 刚说过它**不是**前缀码（`1` 是 `101` 的前缀）。

### 我的解答



### 判卷



## Ex 5.14 `[3]` ▷ —— Kraft ⇒ 存在前缀码（书页 95，解答 p.104）

> **题目**（书页 95）：Prove the result stated above, that for any set of codeword lengths
> $\{l_i\}$ satisfying the Kraft inequality, there is a prefix code having those lengths.
>
> ⚠️ **做完这题再翻到书页 97** —— 那页第一段（"A pictorial view of the Kraft inequality may
> help you solve this exercise."）就是作者给的解法核心图示。

### 我的解答



### 判卷



---

# 单元 B（书页 97-101）

## 例子自算（单元 B）

> 来自 `PLAN.md` §2 刹车点表的 #6 / #7 / #8 / #9 / #11，以及书页 101 的一处小计算。

**（4）下界该是什么**（书页 97，§5.3 的 "Lower bound on expected length" 陈述之后、Proof 之前）。
先写：期望长度 $L(C,X)$ 的下界你猜是什么，以及该用哪个工具证（提示：round 2 的 Ex 2.26）。

**（5）Theorem 5.1 在说什么**（书页 98）。看完陈述、看证明之前，用自己的话写一遍它断言了什么。

**（6）用错码长要多付多少**（书页 98，"The cost of using the wrong codelengths" 小标题之后）。
真实分布是 $\{p_i\}$，而你用的码长对应隐式分布 $\{q_i\}$，平均长度比 $H(X)$ 多出多少？

**（7）Example 5.15 自己跑一遍 Huffman**（书页 99）。读完 Algorithm 5.4 就停，
对 $\mathcal{P}_X=\{0.25,0.25,0.2,0.15,0.15\}$ 自己建树，写下码长与 $L$，再对表 5.5。

**（8）Example 5.18 两个码各造一遍**（书页 100）。
$\mathcal{P}_X=\{0.01,0.24,0.05,0.20,0.47,0.01,0.02\}$，先按「自顶向下贪心等概率二分」造一个、
再按 Huffman 造一个，各算 $L$，再看页边的表 5.7。

**（9）`strings_of_ch` 那 9 个字符**（书页 101）。若每个字符的预测概率都是 0.99，
这 9 个字符总共携带多少信息量？（书上给了 "0.13 bits in total, to be precise"，先自己算）

## Ex 5.19 `[2]` ▷ —— 判定唯一可译（书页 102，**无作者解答**）

> **题目**（书页 102）：Is the code $\{00, 11, 0101, 111, 1010, 100100, 0110\}$ uniquely decodeable?

### 我的解答



### 判卷（AI 独立推导，无作者解答可对照）



## Ex 5.20 `[2]` ▷ —— 三元码的唯一可译（书页 102，**无作者解答**）

> **题目**（书页 102）：Is the ternary code $\{00, 012, 0110, 0112, 100, 201, 212, 22\}$
> uniquely decodeable?

### 我的解答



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
