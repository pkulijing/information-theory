# 第 5 章 拷问（第 3 步）

> **AI 产物，对照原文批改 `RESTATE.md`。** 三类逐一检查：遗漏 / 错误 / 术语正确性幻觉。
> 每条给出书页作为证据。
>
> **`RESTATE.md` 是快照，本文件里的任何一条都不要回去改进那份复述** —— 概念性错误的去处是
> 这里与根目录 `MISTAKES.md`。只有笔误（写错的字、公式打错）才回去订正，本文件末尾单列。

---

## 单元 A（书页 90-97）

**2 条发现，都在「错误」栏；「遗漏」栏与「术语正确性幻觉」栏为空。**

### A1（错误）—— 橡胶手套里的水，对应的就是 Kraft 不等式的左边

**你写的**（Q2 末段）：

> 我并不认为水的总体积在这里有一个完全对等的对应，手套里的水是不可压缩的，但数据是可以压缩的。

**原文**（书页 90，`About Chapter 5`）：

> "Imagine a rubber glove filled with water. If we compress two fingers of the glove, some other
> part of the glove has to expand, because the total volume of water is constant. (Water is
> essentially incompressible.) Similarly, when we shorten the codewords for some outcomes, there
> must be other codewords that get longer, if the scheme is not lossy. **In this chapter we will
> discover the information-theoretic equivalent of water volume.**"

**问题出在「被压缩的是什么」这一步错位了。**

比喻里被捏扁的是**手套的手指**，不是水。作者自己把对应关系写死在同一句里：
"when we **shorten the codewords**" ←→ "if we **compress two fingers of the glove**"。
所以：

| 比喻 | 码的世界 |
| - | - |
| 捏扁两根手指 | 缩短某几个码字 |
| 别处必然鼓起来 | 别的码字必须变长 |
| **水的总体积恒定** | $\sum_i 2^{-l_i}$ 这个总量 —— **就是 Kraft 不等式的左边** |

**数据压缩不是靠压缩「水」实现的，是靠把水挪到该去的地方** —— 把便宜（长）的码字给低概率符号、
贵（短）的码字给高概率符号。总预算一分没变，压缩率却变了。这正好是单元 B（§5.3-§5.4）
整节要做的事：把概率放回来之后，这份固定预算该怎么分。

**你的直觉里有一半是对的，但对的不是那一半。** 比喻确实有一处不严丝合缝，只是不在
「可不可压缩」上，而在**「恒定」这个词上**：Kraft 是 $\le 1$ 而不是 $=1$。装满水的手套对应的
是**完备码**（取等）；不完备的码（比如书页 93 页边点名的 $C_1=\{0,101\}$，$\sum 2^{-l_i}=5/8$）
对应的是**没装满的手套** —— 预算没花完，白白浪费。你要挑这个比喻的毛病，该挑的是这里。

**为什么这条排在第一位**：`PREVIEW.md` 单元 A 那一节写的是「这一单元要交付的，就是那个『水的总体积』
到底是什么」。Kraft 不等式的式子你写对了、约束对象是码长你也答对了，但**没把这个式子和作者
埋的那条线接上** —— 也就是说，本单元的中心结论你拿到了零件，没拿到那句话。

---

### A2（错误）—— 「只考虑前缀码就够了」需要两个方向合起来，只有 Kraft 那一半不够

**你写的**（Q3 末两行）：

> 二者并不是严格的逆命题，McMillan 证明的方向上并不涉及 prefix code。**Kraft 证明的方向支撑了
> 我们只考虑前缀码的选择。**

**前半句是对的，而且比原文更准确** —— 作者在书页 95 用了 "converse" 这个词，但你指出这两条严格
说并不互为逆命题（Kraft：不等式 ⇒ 存在前缀码；McMillan：唯一可译 ⇒ 不等式），这个观察成立。

**后半句错了，而且错的方式正好是你上一句提醒过自己的那件事。**

「只考虑前缀码不损失性能」这句话的完整论证是**两步接力**，缺一步就断：

1. 拿到任意一个唯一可译码 $C$，它的码长 $\{l_i\}$ 满足 $\sum_i 2^{-l_i}\le 1$ —— **这一步是 McMillan**
2. 既然这组码长满足 Kraft 不等式，就存在一个**前缀码**具有同一组码长 —— **这一步是 Kraft**
3. 两个码码长相同 ⇒ 期望长度 $L(C,X)=\sum_i p_il_i$ 相同 ⇒ 换成前缀码没有任何损失

**去掉第 1 步会垮成什么样**：单靠 Kraft 那一步，你只知道「满足不等式的码长有前缀码可用」，
但**完全不知道唯一可译码的码长是否满足那个不等式**。逻辑上还留着一个口子：某个唯一可译码
的码长比任何前缀码都短（即 $\sum 2^{-l_i}>1$），那它就打败了所有前缀码，限定只用前缀码就
真的会损失性能。**McMillan 那一半的全部作用，就是把这个口子堵死。**

**同一个缺口，在同一天露了两次头。** 书页 94 §5.2 开头作者连问两次「最多能有几个码字」，
第二问（码里含一个长度 1 的码字 `0`、其余长度 3 时）你答「对于 prefix code 显然是 4 个……
对于非 prefix code，我想不到一个完整的证明」。堵住那个口子的工具正是 McMillan 方向：
预算 $1-1/2=1/2$，每个长度 3 的码字花 $1/8$，故**任何唯一可译码**最多 4 个，不限于前缀码。
作者在同一处也只给了直觉 —— *"Intuitively, we think this unlikely."*（书页 94），证明留到下一页。

原文对应（书页 95）：

> "We want codes that are uniquely decodeable; prefix codes are uniquely decodeable, and are easy
> to decode. So life would be simpler for us if we could restrict attention to prefix codes.
> **Fortunately, for any source there is an optimal symbol code that is also a prefix code.**"

那个 "Fortunately" 一句所断言的东西，就是上面三步的合成。

---

### Q1 / Q4 / Q5：全对，不列条目

**Q1**：

| 你的断言 | 证据 |
| - | - |
| 前缀码 ⇒ 唯一可译 | 书页 92："A prefix code is uniquely decodeable." |
| 唯一可译 ⇏ 前缀码 | 书页 93-94：$C_6$ 不是前缀码但唯一可译 |
| 前缀码与完备码无子集关系 | 两个方向都有实例：$C_6$ 完备但非前缀（书页 93-94）；$C_1$ 是前缀码但不完备（书页 93 页边："$C_1$ is an incomplete code."） |
| 完备码 ⇒ 唯一可译 | 书页 95 的定义里就写着「uniquely decodeable」，成立 |

**Q4** —— 你指认的步骤准确无误。书页 95 原文：

> "Now assume $C$ is uniquely decodeable, so that for all $x\ne y$, $c^+(x)\ne c^+(y)$.
> Concentrate on the $x$ that have encoded length $l$. There are a total of $2^l$ distinct bit
> strings of length $l$, so it must be the case that $A_l\le 2^l$."

「唯一可译是 $A_l\le 2^l$ 的原因」——就是这一句，一个字不差。

**Q5** —— 也对。$S=1$ 是指数行为的分界，$S>1$ 时 $S^N$ 终将超过 $l_{\max}N$ 这个一次多项式，
与 "$S^N\le l_{\max}N$ 对所有 $N$ 成立" 矛盾；$S\le 1$ 时不矛盾。所以证明能且只能排除 $S>1$，
给出的界就是 1。

---

### 「遗漏」栏为空

`RESTATE.md` 是压缩，不是默写，这一栏空是正常结果。

两条前瞻线索（前缀码与二叉树的对应、codeword supermarket 图）不属于遗漏，
已转存到单元 B 的预览 —— 它们在 Huffman 那里才承重。

---

---

## 单元 B（书页 97-101）

**1 条发现，在「错误」栏；「遗漏」栏与「术语正确性幻觉」栏为空。**

### B1（错误）—— Huffman 的码长**不是**一律不短于 Shannon 信息量，反例就印在同一张表里

**你写的**（Q5 末行）：

> 码长一律不短于 shannon 信息量。

**原文**（书页 99，紧跟那个五符号例子）：

> "The codelengths selected by the Huffman algorithm (column 4 of table 5.5) are **in some cases
> longer and in some cases shorter** than the ideal codelengths, the Shannon information contents
> $\log_2 1/p_i$ (column 3)."

反例就在你刚看过的表 5.5 里：

| $a_i$ | $p_i$ | $h(p_i)=\log_2\frac1{p_i}$ | Huffman 的 $l_i$ | |
| - | - | - | - | - |
| a | 0.25 | 2.0 | 2 | 相等 |
| b | 0.25 | 2.0 | 2 | 相等 |
| **c** | **0.2** | **2.3** | **2** | **短了** |
| d | 0.15 | 2.7 | 3 | 长了 |
| e | 0.15 | 2.7 | 3 | 长了 |

书页 100 的英文 Huffman 码（图 5.6）同样两个方向都有：$q$ 的 $h=10.3$ 而 $l=9$、$j$ 的 $h=10.7$ 而 $l=10$、$z$ 的 $h=10.4$ 而 $l=10$（都短了）；$e$ 的 $h=3.5$ 而 $l=4$（长了）。作者在那里也点了一句 "Observe the disparities between the assigned codelengths and the ideal codelengths $\log_2 1/p_i$."

#### 这个错是从哪来的

$l_i\ge\log_2\frac1{p_i}$ 这件事**是真的**，但它属于 §5.4 —— 那里为了证 Theorem 5.1，把码长取成 $l_i=\lceil\log_2\frac1{p_i}\rceil$，向上取整当然不会比 $\log_2\frac1{p_i}$ 短。

**Huffman 不是那个码。** 你把 §5.4 证明里用的那个构造当成了 §5.5 的算法。

而作者在书页 98 恰好用一个方括号提前堵过这个口子：

> "[**We are not asserting that the optimal code necessarily uses these lengths**, we are simply
> choosing these lengths because we can use them to prove the theorem.]"

那个取整码只是**够用来证定理**的一个码，不是最优码。Huffman 才是最优的，而它之所以能更优，正是因为**允许给某些符号比 $h(p_i)$ 更短的码字**，在别处补回来 —— 平均下来仍满足 $L\ge H$（§5.3 的下界管的是平均，不是逐个符号）。

**往后会撞上**：Ex 5.21 给 $X^2/X^3/X^4$ 造 Huffman 码时，这类「比 Shannon 信息量还短」的符号会成批出现；Ex 5.26 / 5.27 也一样。带着「一律不短于」去做，会以为自己算错了。

---

### Q1 / Q2 / Q3 / Q4 / Q6：全对，不列条目

- **Q1** —— $q_i$ 把 $\{l_i\}$ 变成一个**归一化的概率分布**，Gibbs 不等式才有两个分布可用。就是这一步。
- **Q2 / Q3 / Q4** —— 条件、两件验证、以及那个量是 $D_{\mathrm{KL}}$ 且非负，都对。
- **Q6** —— 你把冲突点认出来了（第 4 章教的是自顶向下按概率均分）。补一句作者没写、但值得记的**解释**：第 4 章你**能自由设计实验**（怎么分随你），所以每步局部最优可以一路做到底；这里分法被「给定的 $\{p_i\}$ + 一个符号一个码字」卡死，**根部那一刀会提前砍掉下面的可能性**。Huffman 从叶子往根反着建，正是为了不在根部先下判断。

### 你的 §5.3 推导比原文更完整，值得留一笔

书页 97 的证明把 Gibbs 不等式当黑箱用，一步跨到 $L\ge H$；你写的是

$$L(C,X)=H(X)+D_{\mathrm{KL}}(p\Vert q)-\log z$$

**把 $D_{\mathrm{KL}}$ 显式留在了式子里。** 这等于顺手把 §5.4「用错码长的代价」那条结论（书页 98）一起证了 —— 作者是把它当成另一节的内容、并且加了「complete code」的前提才写成 $L=H+D_{\mathrm{KL}}$ 的；你的版本多带一个 $-\log z$ 项，**不完备时也成立**，是更一般的形式。你在下面那条又单独注明了「前提是 complete code」，两边都拿到了。

### 「遗漏」栏为空

### 关于你提的：三个 source coding 定理的等价性

**结论：三个陈述，两个定理。** 你数的第二个（书页 81 的 verbal statement）与 Theorem 4.1
**是同一个定理**，只是换了货币；Theorem 5.1 才是另一个，它与前两者**不等价、也互不蕴含**。

#### 三个陈述

| # | 出处 | 形态 |
| - | - | - |
| ① | **Theorem 4.1**，书页 78 | 给定 $\epsilon>0$、$0<\delta<1$，存在 $N_0$，使 $N>N_0$ 时 $\left\lvert\frac1N H_\delta(X^N)-H\right\rvert<\epsilon$ |
| ② | **Shannon's source coding theorem (verbal statement)**，书页 81，§4.4 末尾 | $N$ 个 i.i.d. 变量可以压进**多于** $NH(X)$ 比特而信息损失的风险可忽略（$N\to\infty$）；反过来若压进**少于** $NH(X)$ 比特，则几乎必定丢失信息 |
| ③ | **Theorem 5.1**，书页 98（书页 91 章首先给过一次口语版） | $H(X)\le L(C,X)<H(X)+1$ |

**① 和 ② 连名字都一样** —— 书页 78 那个标的是 "Theorem 4.1 Shannon's source coding theorem"，
书页 81 那个标的是 "Shannon's source coding theorem (verbal statement)"。作者是在**用同一个名字
给同一个定理的两种写法**，不是又证了一个新定理。

#### ① ⟷ ② 的逐项翻译

$H_\delta(X^N)$ 按定义就是「允许失败概率 $\delta$ 时，分块编码所需的最少比特数」（书页 75），
所以两者只差一次换算：

| ② 的措辞 | ① 里对应哪一半 |
| - | - |
| 压进**多于** $NH$ 比特、损失风险可忽略 | $\delta$ 取得**很小**时 $\frac1N H_\delta(X^N)<H+\epsilon$（可达性） |
| 压进**少于** $NH$ 比特、几乎必定丢信息 | $\delta$ 取得**很大**（接近 1）时仍有 $\frac1N H_\delta(X^N)>H-\epsilon$（逆定理） |

Theorem 4.1 里那句 "$0<\delta<1$"（**任意**的 $\delta$）就是把这两半一次装进去的装置。
作者在书页 78 陈述定理**之前**那段话说的正是这件事：

> "As long as we are allowed a tiny probability of error $\delta$, compression down to $NH$ bits
> is possible. **Even if we are allowed a large probability of error, we still can compress only
> down to $NH$ bits.** This is the source coding theorem."

#### 作者自己说的「等价」，说的是 ② 与 AEP，不是 ② 与 ①

书页 81 原文：

> "The 'asymptotic equipartition' principle is equivalent to: [② 的陈述] …
> **These two theorems are equivalent** because we can define a compression algorithm that gives
> a distinct name of length $NH(X)$ bits to each $\mathbf{x}$ in the typical set."

所以书里的链条是 **AEP ⟺ ②**，而 **①** 是 ② 的形式化版本（$H_\delta$ 那套记号），§4.5 的证明
用的也正是典型集与大数律。三者讲的是同一件事的三种表述：机制（AEP）、口语（②）、形式（①）。

**顺带一处不严谨，与你对 Ex 5.14 题解的判断同类**：他给的那句理由（"because we can define a
compression algorithm that gives a distinct name of length $NH$ bits to each $\mathbf{x}$ in the
typical set"）只支撑了 **AEP $\Rightarrow$ ② 的可达性那一半**。逆定理那一半（少于 $NH$ 必丢信息）
要另外论证：典型集里每个元素概率都 $\approx2^{-NH}$，所以随便挑 $2^{N(H-\epsilon)}$ 个也只盖住
$\approx2^{-N\epsilon}$ 的概率，$N$ 一大就趋于 0。**「equivalent」这个词他用得比证出来的松。**

#### 而 ③ 与前两者确实不等价

| | ① / ②（同一个定理） | ③ Theorem 5.1 |
| - | - | - |
| 编码对象 / 码长 | 一整块 $N$ 个符号 / 定长 | 一个符号 / 变长 |
| 有损吗 | **有损**（失败概率 $\delta$） | **无损** |
| 渐近吗 | **是**，要 $N\to\infty$ | **否**，有限系综直接成立 |
| 结论的形状 | 极限意义下的等式（每符号恰好 $H$ 比特） | 一个**区间**，1 比特宽度消不掉 |

①/② 推不出 ③ —— 它们讲的是分块有损方案，对「一符号一码字且无损」这个约束下能做到什么，一个字没说。
③ 推不出 ①/② —— 符号码那 1 比特开销去不掉，而 ①/② 要求逼近到任意 $\epsilon$。

**它们的联系不是等价，是「$H$ 总是那个答案」。** 换编码机制、换有损无损、换渐近非渐近，出来的还是 $H$
—— 这就是作者在书页 91 写的 "We **again** verify the fundamental status of the Shannon information
content and the entropy."

另有一条**具体的**连接（仍不是等价）：把 ③ 用在 $X^N$ 上，每符号开销降到 $1/N$ 以下，也能逼近 $H$，
而且是**无损**的。作者在书页 101 明说这是权宜之计，代价两条：丢掉即时可解码性；要为海量串算概率、
建一棵巨大的树。**这条路存在但不划算，所以第 6 章换的是另一套机制。**

### 笔误

「码长一律不短**语** shannon 信息量」→ 不短于（但这句话本身的对错见 B1）；「符号码的**的** source coding 定理」；「证明了**他**非负」→ 它。
