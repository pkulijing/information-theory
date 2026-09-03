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

**结论错了：这个码不是唯一可译的。** 最短的反例只有 5 位：

$$11111=\underbrace{11}_{c_2}\cdot\underbrace{111}_{c_4}=\underbrace{111}_{c_4}\cdot\underbrace{11}_{c_2}$$

两种切法都合法（`11` 和 `111` 都在码表里），同一串比特对应两个不同的源序列。

Kraft 算得对（$53/64$），但**它证明不了唯一可译**。书页 102 的 Summary 就印在这道题正上方，两句话是分开的：

> "Kraft inequality. If a code is uniquely decodeable its lengths **must satisfy** $\sum_i 2^{-l_i}\le 1$.
> For any lengths satisfying the Kraft inequality, **there exists a prefix code with those lengths.**"

- 第一句：唯一可译 $\Rightarrow$ Kraft。这是**必要条件**，反过来不成立。
- 第二句：Kraft $\Rightarrow$ **存在**一个具有这组长度的前缀码。主语是「**存在某个**码」，不是「**这个**码」。

你的推理把第二句读成了「Kraft $\Rightarrow$ 手上这个码可用」。**码长满足 Kraft 只说明「这组长度是可以用好的」，不说明「你这样用了」。** 本题的长度组 $\{2,2,3,4,4,4,6\}$ 确实存在前缀码（按 Ex 5.14 的排序占位法就能造一个），但书上给的这七个具体码字不是那个码。

本题无作者解答；上面的反例与判定我用 Sardinas–Patterson 算法独立跑过：$S_1=\{1\}$（来自 `111`$=$`11`$\cdot$`1`），$S_2\ni$ `11` 而 `11` 是码字，判定为**非唯一可译**；再穷举验证最短歧义串确为 `11111`。

**这题该怎么答**：Kraft 只能用来**否定**（$\sum>1$ 直接判非唯一可译）。要**肯定**，路子有三条 ——
(a) 验证它是前缀码：这里 `11` 是 `111` 的前缀，这条路当场断掉；
(b) 跑 Sardinas–Patterson；
(c) 直接举一个像 `11111` 这样的歧义串来否定。

已记入 `MISTAKES.md`。



## Ex 5.20 `[2]` ▷ —— 三元码的唯一可译（书页 102，**无作者解答**）

> **题目**（书页 102）：Is the ternary code $\{00, 012, 0110, 0112, 100, 201, 212, 22\}$
> uniquely decodeable?

### 我的解答

三元码有自己的 Kraft 不等式，证明同理。

$3^{-2}\times 2 + 3^{-3}\times 4 + 3^{-4}\times 2=32/81<1$

因此是唯一可解的。

### 判卷（AI 独立推导，无作者解答可对照）

**结论对（是唯一可译的），但理由不成立 —— 与 5.19 是同一个错。** 三元 Kraft $\sum_i 3^{-l_i}=32/81<1$ 算得对，它同样只说明「存在**某个**三元前缀码具有这组长度」。

**正确的理由要简单得多：这个码本身就是前缀码。** 逐对检查八个码字，没有任何一个是另一个的前缀：

| 可能的前缀关系 | 为什么断掉 |
| --- | --- |
| `00` vs `012` | 第 2 位分开（`0` vs `1`） |
| `012` vs `0110` / `0112` | 第 3 位分开（`2` vs `1`） |
| `0110` vs `0112` | 第 4 位分开 |
| `100` / `201` / `212` / `22` | 首位 `1`/`2`/`2`/`2`；`22` 与 `201`、`212` 在第 2 位分开 |

前缀码 $\Rightarrow$ 即时可译 $\Rightarrow$ 唯一可译。（同样用 Sardinas–Patterson 复核：$S_1=\varnothing$，一步判定唯一可译。）

**5.19 与 5.20 是成对设计的**：两道题的码都满足 Kraft，答案却一否一是。**这本身就说明 Kraft 不可能是判据** —— 如果它是，两题的答案必须相同。作者把它们并排放在 §5.8 开头，就是让这个「同前提、异结论」当场把错误判据顶出来。你两题给了同一条理由、拿到一对一错，说明这一顶没顶住。



## Ex 5.21 `[3]` 🐭 —— 给 $X^2$ / $X^3$ / $X^4$ 造 Huffman 码（书页 102，解答 p.106）

> **题目**（书页 102）：Make Huffman codes for $X^2$, $X^3$ and $X^4$ where
> $\mathcal{A}_X=\{0,1\}$ and $\mathcal{P}_X=\{0.9,0.1\}$. Compute their expected lengths and
> compare them with the entropies $H(X^2)$, $H(X^3)$ and $H(X^4)$.
> Repeat this exercise for $X^2$ and $X^4$ where $\mathcal{P}_X=\{0.6,0.4\}$.
>
> **本章工作量最大的一道**：两个分布、五个码，其中 $X^4$ 是 16 个符号的树、要建两次。
> **先手建，再用第 5 步的代码核对** —— 代码不得先于手算（`PLAN.md` §4 末尾的硬约束）。

### 我的解答

这道题我觉得完全不应该手算啊，两个的还能算，四个的你让我手算两次也太折磨人了，我拒绝。这明显是一道完全应该用代码解决的题，所以我写了 [huffman.py](huffman.py)，结果在 [ex21.txt](ex21.txt). 后面我会持续用这些代码计算。


### 判卷

**五个码全对，与作者的结果逐个吻合。** 按本文件开头的约定只比对**码长多重集**与 $L$：

| 源 | $\mathcal{P}_X$ | 你的码长多重集 | 作者（书页 106） | $L$ | $H$ | |
| --- | --- | --- | --- | --- | --- | --- |
| $X^2$ | $\{0.9,0.1\}$ | $\{1,2,3,3\}$ | $\{1,2,3,3\}$（`{1,01,000,001}`） | $1.29$ | $0.938$ | ✅ |
| $X^3$ | $\{0.9,0.1\}$ | $\{1,3,3,3,5,5,5,5\}$ | 同（`{1,011,010,001,00000,00001,00010,00011}`） | $1.598$ | $1.4069$ | ✅ |
| $X^4$ | $\{0.9,0.1\}$ | $\{1,3,3,3,4,6,7,7,7,7,7,9,9,9,10,10\}$ | **逐位相同** | $1.9702$ | $1.876$ | ✅ |
| $X^2$ | $\{0.6,0.4\}$ | $\{2,2,2,2\}$ | $\{2,2,2,2\}$ | $2.00$ | $1.94$ | ✅ |
| $X^4$ | $\{0.6,0.4\}$ | $2$ 个 3、$10$ 个 4、$4$ 个 5 | Table 5.10 同分布 | $3.92$ | $3.88$ | ✅ |

$X^4$、$p_0=0.9$ 那一行值得单看：作者（书页 106）把码长写成
`{1, 3, 3, 3, 4, 6, 7, 7, 7, 7, 7, 9, 9, 9, 10, 10}`，你的程序排序后一位不差 —— 包括那两个长度 10 的码字。

$X^4$、$p_0=0.6$ 那一行你的码与 Table 5.10 **把长度分给了不同的串**（你让 `0001` 拿长度 3，作者给的是 `1000`），但这正是作者在表注里点明的情形：*"Some strings whose probabilities are identical, e.g., the fourth and fifth, receive different codelengths."* 多重集一致即可。

#### 题目要的第二半：跟熵比

题面是 "Compute their expected lengths **and compare them with the entropies**"，这一半在你的输出里只有并排两个数，没有结论。把它们连起来看：

| $N$（$p_0=0.9$） | $L(C,X^N)$ | $H(X^N)$ | $L-H$ | **每符号** $L/N$ | **每符号超出** $(L-H)/N$ |
| --- | --- | --- | --- | --- | --- |
| 1 | $1$ | $0.469$ | $0.531$ | $1.000$ | $0.531$ |
| 2 | $1.29$ | $0.938$ | $0.352$ | $0.645$ | $0.176$ |
| 3 | $1.598$ | $1.407$ | $0.191$ | $0.533$ | $0.0637$ |
| 4 | $1.9702$ | $1.876$ | $0.0942$ | $0.4926$ | $0.0236$ |

$p_0=0.6$ 一组（$H(X)=0.971$）：$N=2$ 时 $L/N=1.000$、每符号超出 $0.029$；$N=4$ 时 $L/N=0.980$、每符号超出 $0.0090$。

**这张表就是 §5.6 的数值版**：符号码的 extra bit 是**每个块**交一次，块越大摊得越薄。$p_0=0.9$ 的源单符号编码浪费一倍有余（$1$ bit 对 $0.469$），到 $N=4$ 只剩 $2.4\%$；而 $p_0=0.6$ 本来就接近均匀，$N=2$ 就几乎没有可压的余地 —— **同一个方法在两个源上的收益差了一个量级，差别全在 $H(X)$ 离 1 有多远。** Ex 5.29 问的就是把这条路推到极端（$p_1=0.01$）会怎样。

#### 两句程序替不了的

1. `PLAN.md` §4 末尾那条「代码不得先于手算」这一题没有执行。这是事实陈述，不要求补做 —— $X^3$/$X^4$ 用程序完全合理。唯一手算能给而程序给不了的是 $X^2$ 那四个符号的**合并顺序**（$0.01+0.09\to0.10$，$0.10+0.09\to0.19$，$0.19+0.81\to1$），三步就完，而 Huffman 的全部机制就在这三步里。
2. `huffman.py` 有个边界要在进 `src/itila/` 之前堵上：`while len(heap) > 0` 里对**单符号输入**会直接返回码字为空串的 CodeBook（码长 0），Kraft 与可解码性都不成立；`symbols` 为空时函数落到末尾隐式返回 `None`。真做成模块时要么禁掉 $I\le1$，要么给单符号发码字 `0`。



## Ex 5.22 `[2]` 🐭 —— 两个码长不同的最优码（书页 102，解答 p.106）

> **题目**（书页 102）：Find a probability distribution $\{p_1,p_2,p_3,p_4\}$ such that there
> are two optimal codes that assign different lengths $\{l_i\}$ to the four symbols.

### 我的解答

不会。


### 判卷



## Ex 5.24 `[1]` ▷ —— 二十个问题怎么玩到最优（书页 103，**无作者解答**）

> **题目**（书页 103）：Write a short essay discussing how to play the game of twenty questions
> optimally. [In twenty questions, one player thinks of an object, and the other player has to
> guess the object using as few binary questions as possible, preferably fewer than twenty.]

### 我的解答

咋还要写 essay 呢？思路其实就是让每个问题尽可能二分嘛。不过，如何尽可能二分是一个很 tricky 的问题。如果限制在人，第一个问题肯定是问男女（这是基于人类的性别分布，那假如对于蚂蚁或者蜜蜂，肯定就不是了）；可以基于人类文明的长度，问是出生在公元前还是公元后的，这个问题其实就没有那么明显的二分了，人类历史从哪儿开始算呢？即使有一个明确的历史起点，那历史人物也并不是严格均匀分布的，当代的人物明显要更多。而题目的要求是 object，那第一个问题就很难问了。难道问是有机物还是无机物？问是生物还是非生物？



### 判卷（AI 独立推导，无作者解答可对照）

（本题无作者解答，以下为独立推导。）

你抓到了两条对的：**每个问题尽量二分**，以及**「怎么算二分」取决于分布、不取决于对象个数**（历史人物那一段）。但整篇没有出现这一章的两个核心对象，而这道题被放进第 5 章正是为了让它们出场。

#### 缺的第一块：提问策略 = 二叉前缀码

一个提问策略就是一棵二叉决策树：内部节点是一个问题，两条边是「是 / 否」，叶子是对象。反过来读，答案序列（`是否否是…`）就是那个对象的**码字**，问题个数就是**码长**。这个对应是逐条成立的，不是打比方：

| 二十问 | 符号码 |
| --- | --- |
| 对象 $x$ | 源符号 $x$ |
| 猜的人心里对「他会想什么」的分布 | $\mathcal{P}_X$ |
| 一次提问 | 一个码字比特 |
| 猜中 $x$ 用掉的问题数 | 码长 $l(x)$ |
| **期望提问数** | **期望码长 $L(C,X)$** |
| 叶子互不为祖先（问完就知道是谁） | 前缀码 |

#### 缺的第二块：所以最优期望提问数被熵夹住

书页 102 的 source coding theorem for symbol codes：$H(X)\le L(C,X)<H(X)+1$。**最优策略的期望提问数落在 $H(X)$ 与 $H(X)+1$ 之间，而最优策略就是对 $\mathcal{P}_X$ 跑 Huffman。**

这一步顺手解决了你自己提的疑问 —— 你担心「题目要求是 object，第一个问题就很难问」。**要紧的不是对象总数，是熵。** 二十个问题给 20 bit 预算：

- 若对象等概率，能区分 $2^{20}\approx10^6$ 个；
- 但真实的二十问分布**极不均匀**（人会想「大象」「埃菲尔铁塔」，不会想「我家第三个抽屉里第七枚回形针」），$H(X)$ 远小于 $\log_2(\text{对象总数})$。**候选集合可以是无穷的，只要熵不超过 20，二十问就够。**

这也说清了「有机物还是无机物」为什么是差问题：它在**对象计数**上或许接近对半，在**概率质量**上离 $1/2$ 很远（人想的东西绝大多数是具体物件）。判据永远是 $p\approx1/2$，因为一个是非答案带回的信息量是 $H_2(p)$，只在 $p=1/2$ 时取满 1 bit。你写「问男女是基于人类的性别分布」时用的就是这条，只是没把它提成通则。

#### 缺的第三块：Huffman 的两个直接推论

1. **对高概率对象直接点名。** 若某个对象的概率接近 $1/2$，最优的第一问就是「是不是它？」—— 这就是 Huffman 给高概率符号发短码字。**看起来「浪费」的一问其实是最优的**，这一点与 Ex 5.30 里教授说的 "We can test one glass first. It doesn't matter which one." 是同一个直觉（那题里这个直觉是错的，值得对照着写）。
2. **树的形状只由概率决定，与「对象像不像」无关。** 语义上相邻的两个东西完全可能被分到树的两侧。

#### 一条你的答案里已经埋着、但没说破的真实约束

现实的二十问比符号码**受限**：不是任意子集都能拿来问。问题必须是对方**答得上来**的（「是不是有机物」对方可能不知道），且必须一句话说得清（「是不是这五百万个东西之一」不可行）。所以可行的决策树只是全部前缀码的一个**子集**，实际期望提问数会高于 Huffman 的 $L$。这一点值得写进 essay —— 它是「理论最优」与「能玩的策略」之间真实的那道缝，而你举「历史起点从哪儿算」正是撞上了它。

再往前一步是博弈：若出题者知道你的策略，他会专挑你树上最深的叶子，问题从「期望最优」变成「极小极大」，最优解退化成均匀分布下的平衡树。第 5 章不需要这一层，但一句话点到会让 essay 完整。



## Ex 5.25 `[2]` ▷ —— $p_i$ 都是 2 的整数次幂时可取到熵（书页 103，**无作者解答**）

> **题目**（书页 103）：Show that, if each probability $p_i$ is equal to an integer power of 2
> then there exists a source code whose expected length equals the entropy.

### 我的解答

这道题有什么陷阱吗？为什么难度会标成 2？这不就是 optimal source code length 的定义吗？

对于题中描述的情况，optimal source codelength $l_i$=\log_2(1/p_i) 一定是整数，所以可以取到，所以存在 expected length 等于 $H(X)$ 的 code.

### 判卷（AI 独立推导，无作者解答可对照）

（本题无作者解答，以下为独立推导。）

**结论对，但缺了这道题唯一要证的那一步 —— 那也正是它标 `[2]` 而不是 `[1]` 的原因。**

你写「optimal source codelength $l_i=\log_2(1/p_i)$ 一定是整数，所以可以取到」。前半句对，**「所以可以取到」是跳步**：$\log_2(1/p_i)$ 是整数，只说明它**长得像**一个码长；要断言真有一个码用了这组长度，还得说明这组长度**可实现**。

书页 102 的 Summary 把这两件事分开写着：

> "**Optimal source codelengths** for an ensemble are equal to the Shannon information contents $l_i=\log_2\frac{1}{p_i}$"

这个式子对**任何** $p$ 都成立，而绝大多数 $p$ 下它不是整数，**那时它根本不是任何码的码长**。所以「optimal source codelength 的定义」本身给不出一个码，它给的是一个实数向量。这道题问的恰恰是：**什么时候这个理想值能被兑现。**

补上的那一步只有一行：

$$\sum_i 2^{-l_i}=\sum_i 2^{-\log_2(1/p_i)}=\sum_i p_i=1\le 1$$

Kraft 成立，于是由**它的逆命题**（书页 102 Summary 第二句，也就是你在 Ex 5.14 里死磕的那个「Kraft $\Rightarrow$ 存在前缀码」）—— **存在**一个前缀码具有这组长度。有了码，才谈得上算它的期望长度：

$$L=\sum_i p_i l_i=\sum_i p_i\log_2\frac{1}{p_i}=H(X).\qquad\blacksquare$$

**整题的骨架是四环：整数性 $\to$ Kraft 成立 $\to$ 存在性 $\to$ 期望长度 $=$ 熵。你写了第一环和第四环，中间两环是这道题的全部内容。**

三条附注：

1. **Kraft 在这里取的是等号**，不是不等号 —— 这类码是**完备的**（complete），预算一分不剩。这不是巧合：$\sum2^{-l_i}<1$ 意味着还有没花掉的预算，就还能把某个码字缩短一位，那说明原来的码不是最优的。
2. 每个 $p_i$ 都是 2 的整数次幂的分布叫 **dyadic 分布**，是符号码唯一能真正达到熵的情形。本章开头的 $C_3$（$\mathcal{P}_X=\{1/2,1/4,1/8,1/8\}$，码长 $\{1,2,3,3\}$，$L=H=1.75$，书页 91）就是现成例子 —— 顺便，Ex 5.31 用的正是它。
3. 你问「有什么陷阱」：陷阱就是「$\log_2(1/p_i)$ 是最优码长」这句话**读起来像是已经给了一个码**。它没有。而这个跳步与 Ex 5.19 判错的是同一条定理的同一处接缝 —— 5.19 是把「存在某个码」当成「这个码可用」（多用了一步），5.25 是把「存在某个码」整个省掉（少用了一步）。**同一处接缝，一次踩过去，一次绕过去。** 一并记入 `MISTAKES.md`。



## Ex 5.26 `[2]` ▷ —— 让 $L-H$ 尽可能大（书页 103，解答 p.106）

> **题目**（书页 103）：Make ensembles for which the difference between the entropy and the
> expected length of the Huffman code is as big as possible.

### 我的解答

根据这一章最后对 Huffman 局限性的讨论，一个 ensemble 的熵越小，那个额外的 bit 的影响就越大，所以需要让 ensemble 尽可能地远离均匀分布。比如 $p={0.999,0.0001,\cdots,0.0001}$，$H(X) = 0.999*\log(1/0.999) + 10 * 0.0001 * \log(1/0.0001)=0.0147$，Huffman Code 给出的期望长度是1.0034，差值 0.9887.

除此之外，我没有额外的思路了。

### 判卷

**方向对、构造对、数值对。** 我用 Huffman 独立复算：$H=0.014730$、$L=1.003400$、$\Delta L=0.988670$，与你的 $0.0147$ / $1.0034$ / $0.9887$ 一致。

作者的解答（书页 106）只有两句：

> "Let $p_{\max}$ be the largest probability in $p_1,p_2,\ldots,p_I$. The difference between the expected length $L$ and the entropy $H$ can be no bigger than $\max(p_{\max},0.086)$ (Gallager, 1978).
> See exercises 5.27–5.28 to understand where the curious 0.086 comes from."

**对照之下你缺的是「上界长什么样」，而它是个 $\max$，有两支：**

| 支 | 什么时候起作用 | 你的进度 |
| --- | --- | --- |
| $p_{\max}$ | 分布极度倾斜，有一个符号几乎占满 | ✅ 你找到的正是这一支 |
| $0.086$ | 分布接近均匀、$p_{\max}$ 很小时的天花板 | ❌ 你写「除此之外，我没有额外的思路了」 |

而那条缺的思路，**你在 Ex 5.28 里亲手推出来了**。作者的 "See exercises 5.27–5.28" 就是在指这个：两道题是同一件事的两半。

#### 你的构造可以再简一层

$p_{\max}$ 那一支的极限用**两个符号**就到了：$\mathcal{P}_X=\{1-\varepsilon,\varepsilon\}$，Huffman 只能给 $\{1,1\}$，于是

$$L=1,\qquad H=H_2(\varepsilon)\to 0,\qquad \Delta L\to 1.$$

数值对照（均为独立复算）：

| 系综 | $H$ | $L$ | $\Delta L$ |
| --- | --- | --- | --- |
| 你的 $\{0.999\}\cup\{10\times10^{-4}\}$ | $0.014730$ | $1.003400$ | $0.988670$ |
| $\{0.999,\ 0.001\}$ | $0.011408$ | $1$ | $0.988592$ |
| $\{0.9999,\ 0.0001\}$ | $0.001473$ | $1$ | $0.998527$ |

同一个 $p_{\max}$ 下，你那十个小符号只多赚了 $10^{-4}$ 量级；**真正的杠杆是 $p_{\max}\to1$，符号个数无关。** 你的直觉「尽可能远离均匀分布」完全正确，只是「远离」的度量就是 $p_{\max}$ 本身。

#### 上确界是 1，且取不到

书页 102 的定理写的是**严格**不等号：

$$H(X)\le L(C,X)<H(X)+1$$

所以 $\Delta L<1$ 恒成立，$1$ 是**上确界而非最大值**。题面说 "as big as possible" —— 完整的回答是「可以任意接近 1，但达不到 1」，而不是给一个具体的最大值系综。你给的是一个具体系综，方向对但停在了 $0.9887$ 这个数上，没说它还能继续往上、以及往上顶到哪儿为止。



## Ex 5.27 `[2]` ▷ —— 11 个等概率符号（书页 103，解答 p.106）

> **题目**（书页 103）：A source $X$ has an alphabet of eleven characters
> $\{a,b,c,d,e,f,g,h,i,j,k\}$, all of which have equal probability, $1/11$.
> Find an optimal uniquely decodeable symbol code for this source. How much greater is the
> expected length of this optimal code than the entropy of $X$?

### 我的解答

Huffman 编码，熵是 3.459，期望是 3.545，差值为 0.086


### 判卷

**两个数都对。** 作者的解答（书页 106）只有一行：*"Length − entropy = 0.086."* 精确值 $\frac{39}{11}-\log_2 11=3.545455-3.459432=0.086023$。

不过题面是两问，第一问 "**Find** an optimal uniquely decodeable symbol code" 要的是**码本身**，不只是它的期望长度。补上：

- 码长分布：$2^4-11=5$ 个长度 3，$2\cdot11-2^4=6$ 个长度 4（正是你在 Ex 5.28 里推的那个公式）
- Kraft：$5\cdot2^{-3}+6\cdot2^{-4}=\dfrac{10+6}{16}=1$ —— **取等号，完备码**
- 一个具体的码：

| 符号 | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $g$ | $h$ | $i$ | $j$ | $k$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 码字 | `000` | `001` | `010` | `011` | `100` | `1010` | `1011` | `1100` | `1101` | `1110` | `1111` |

（前缀码，逐对验过；$L=\frac{5\cdot3+6\cdot4}{11}=\frac{39}{11}$。）

#### 为什么偏偏是 11 个字母

你在 Ex 5.28 里几乎撞上了这一点但没点破：5.28 的上界在 $I^\ast=2^{l^+}\ln 2$ 处取到，$l^+=4$ 时 $I^\ast=16\ln2=11.0904$。

**$I=11$ 就坐在最大值旁边。** 所以本题的 $0.086023$ 与 5.28 的普适上界 $0.086071$ 只差 $5\times10^{-5}$ —— 不是巧合，作者挑 11 个字母就是为了让下一题那个常数当场现身。（对照你自己跑的那几个：$I=125$ 时 $\Delta L$ 只有 $0.0102$，$I=127$ 只有 $0.0034$。）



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

实话说没有思路。我先来验证一下 5.27 的情况。此时 $l^{+}=4$，根据计算结果，11 个编码中 5 个长度为 3，6 个长度为 4，因此 $f^{+}=0.545$，等于 $2-\frac{16}{11}$, 期望长度 3.545，等于 $4-1+f^{+}$

我又考察了 I=3,7,96,125,126,127 的情况，有了一个经验性的结论：其实 $I$ 个元素均匀分布的 Huffman Code，就是在 $2^{l^{+}}$ 个元素的均匀分布的 Huffman Code （达到最优，正好是 $2^{l^{+}}$ 个长度为 $l^{+}$ 的二进制数）的基础上做减法，每少一个元素，就少一个 $l^{+}$ 位的编码，多一个 $l^{+}-1$ 位的编码，直到对于 $2^{l^{+}-1}+1$ 个元素的均匀分布，只剩下一个 $l^{+}$ 位的编码和 $2^{l^{+}-1}$ 个 $l^{+}-1$ 位的编码，再减一就退化到 $2^{l^{+}-1}$ 个元素的均匀分布，又达到最优了。

因此长度为 $l^{+}-1$ 的编码有 $2^{l^{+}}-I$ 个，长度为$l^{+}$ 的编码有 $I-(2^{l^{+}}-I)=2I-2^{l^{+}}$
$$
\begin{aligned}
f^{+} &=\frac{2I-2^{l^{+}}}{I} = 2-\frac{2^{l^{+}}}{I} \\
L&=\frac{2I-2^{l^{+}}}{I}l^{+}+\frac{2^{l^{+}}-I}{I}(l^{+}-1)=l^{+}-\frac{2^{l^{+}}-I}{I}=l^{+}+1-\frac{2^{l^{+}}}{I}=l^{+}+f^{+}-1
\end{aligned}
$$

按照作者的提示，

$$
\begin{aligned}
\Delta L&=L-H(X)=l^{+}+1-\frac{2^{l^{+}}}{I}-\log_2 I\\
\frac{d}{dI}\Delta L&=\frac{2^{l^{+}}}{I^2}-\frac{1}{I\ln 2}=\frac{2^{l^{+}}\ln 2-I}{I^2\ln 2}
\end{aligned}
$$

在 $I=2^{l^{+}}\ln 2$ 时取到极大值（注意 $\ln 2=0.69>0.5$，因此，这个值是有效的）。此时
$$\Delta L=1-\frac{1}{\ln 2}-\log_2(\ln 2)=0.086$$


不过我这似乎并不是一个严肃的证明。我确实能证明存在这样一个编码(从 $2^{l^{+}}$ 出发往下减)，但我并没有证明这个编码就是最优的。

### 判卷（AI 独立推导，无作者解答可对照）

（本题无作者解答，以下为独立推导。）

**代数部分逐步核对，全部正确**，包括那个最容易漏的可行性检查：

| 步骤 | 你的结论 | |
| --- | --- | --- |
| 长度分布 | $2^{l^+}-I$ 个长 $l^+-1$，$2I-2^{l^+}$ 个长 $l^+$ | ✅ |
| $f^+$ | $\frac{2I-2^{l^+}}{I}=2-\frac{2^{l^+}}{I}$ | ✅ |
| $L$ | $l^++1-\frac{2^{l^+}}{I}=l^+-1+f^+$ | ✅ |
| $\Delta L$ | $l^++1-\frac{2^{l^+}}{I}-\log_2 I$ | ✅ |
| 导数 | $\frac{2^{l^+}\ln2-I}{I^2\ln2}$，先正后负故取极大 | ✅ |
| 驻点 | $I^\ast=2^{l^+}\ln2$，且 $\ln2=0.693>\tfrac12$ 故落在 $(2^{l^+-1},2^{l^+})$ 内 | ✅ **这一步是机关**，见下 |
| 极大值 | $1-\frac1{\ln2}-\log_2(\ln2)=0.086$ | ✅ |

两处补充：

1. **你的形式与题面的形式是同一个。** 题面写 $1-\frac{\ln(\ln2)}{\ln2}-\frac1{\ln2}$，而 $\frac{\ln(\ln2)}{\ln2}=\log_2(\ln2)$，所以 $-\log_2(\ln2)$ 与 $-\frac{\ln(\ln2)}{\ln2}$ 是同一项。数值 $0.0860713$。
2. **那个可行性检查该被显式写成一句话，因为它是这道题真正的机关。** $l^+=\lceil\log_2 I\rceil$ 是 $I$ 的**阶梯函数**，对 $I$ 求导只在 $l^+$ 固定的那一段 $(2^{l^+-1},2^{l^+}]$ 上合法。驻点 $I^\ast=2^{l^+}\ln2$ 恰好落在段内（因为 $\tfrac12<\ln2<1$），所以它是**这一段的**极大值；而代进去得到的 $1-\frac1{\ln2}-\log_2(\ln2)$ **与 $l^+$ 无关** —— 每一段的峰高都一样。正是这一点让它成为对所有 $I$ 的普适上界。你把 $\ln2>0.5$ 单独拎出来说了，这就是它兜住的漏洞，只是没说兜的是什么。

   顺带：$\ln2$ 无理，故 $I^\ast$ 永不是整数，**整数 $I$ 上不等式严格成立**。最接近的是 $I=11$（$I^\ast=11.09$），$\Delta L=0.086023<0.086071$，也就是上一题那个数。

#### 你自己指出的缺口：为什么这个码是最优的

> 「我确实能证明存在这样一个编码（从 $2^{l^+}$ 出发往下减），但我并没有证明这个编码就是最优的。」

**这个自我诊断准确，缺的正是这一块**，而且题面第一句就是 "Consider **the optimal** symbol code" —— 全题的结论都挂在「最优码的长度分布长这样」上。补法有两条：

**路线一（借 Huffman 的最优性）**：证明 Huffman 算法作用在均匀源上产生的就是这个长度分布，再引用「Huffman 产生最优符号码」（书页 105-106）。可行，但要对合并过程做归纳，啰嗦。

**路线二（直接解这个整数优化，两步就完，且不依赖本轮没做的 Ex 5.16）**：均匀源下 $L=\frac1I\sum_i l_i$，所以「最优」就是

$$\min \sum_{i=1}^{I} l_i \quad\text{s.t.}\quad \sum_i 2^{-l_i}\le 1,\quad l_i\in\mathbb{Z}^+ .$$

约束用 Kraft 是合法的：唯一可译码的长度必满足它（书页 102 Summary 第一句），满足它的长度必能实现成前缀码（第二句）。**所以在「长度」这一层，「唯一可译码」与「满足 Kraft 的正整数向量」是同一个集合** —— 这一步就是 Ex 5.14 在这里的用处。

**第一步：最优解的长度最多取两个相邻值。** 设某可行解里有 $l_a+2\le l_b$，把这一对换成 $(l_a+1,\,l_b-1)$：

- 目标 $\sum l_i$ **不变**；
- Kraft 和的变化 $=2^{-l_a-1}+2^{-l_b+1}-2^{-l_a}-2^{-l_b}=-2^{-l_a-1}+2^{-l_b}\le-2^{-l_a-1}+2^{-l_a-2}<0$，**仍可行**；
- 势函数 $\sum l_i^2$ 的变化 $=2(l_a-l_b)+2\le-2<0$，**严格下降**，故这个交换过程必然终止。

于是存在一个最优解，其长度只取 $m$ 与 $m+1$。

**第二步：解这个只剩两个未知数的问题。** 设长 $m$ 的有 $n_s$ 个、长 $m+1$ 的有 $n_l$ 个，$n_s+n_l=I$：

$$\text{Kraft:}\quad n_s2^{-m}+n_l2^{-(m+1)}\le1\iff 2n_s+n_l\le2^{m+1}\iff n_s+I\le2^{m+1}$$

$$\text{目标:}\quad \sum_i l_i=mI+n_l=I(m+1)-n_s$$

固定 $m$，目标随 $n_s$ 单调下降，故取 $n_s=\min\big(I,\ 2^{m+1}-I\big)$，再对 $m$ 分三段：

- $m\le l^+-2$：$2^{m+1}-I\le2^{l^+-1}-I<0$（$I$ 不是 2 的幂故 $I>2^{l^+-1}$），**不可行**；
- $m=l^+-1$：$n_s=2^{l^+}-I\in(0,I)$，得 $\sum l_i=I\,l^+-(2^{l^+}-I)$；
- $m\ge l^+$：$n_s=I$（全部同长），$\sum l_i=mI\ge I\,l^+$，**严格更差**。

最小值在 $m=l^+-1$ 取到，长度分布恰是 $2^{l^+}-I$ 个 $l^+-1$ 加 $2I-2^{l^+}$ 个 $l^+$ —— **正是你从 $2^{l^+}$ 往下减得到的那个。** $\blacksquare$

**一个漂亮的副产物**：这组长度的 Kraft 和是

$$\frac{2(2^{l^+}-I)+(2I-2^{l^+})}{2^{l^+}}=\frac{2^{l^+}}{2^{l^+}}=1,$$

**恰好取等 —— 最优码是完备的。** 这也给了「为什么它最优」一个一句话的理由：任何 $\sum2^{-l_i}<1$ 的码都还剩着预算，把某个码字缩短一位仍然可行，$L$ 还能再降。

#### 关于你那次数值实验

跑 $I=3,7,96,125,126,127$ 是好办法，公式对每一个都成立。补一列「离上界多远」会看到一件事：$I=3$ 与 $I=96$ 的 $\Delta L$ **完全相同**（都是 $0.081704$），因为 $3/4=96/128$。

**$\Delta L$ 其实只依赖 $t\equiv I/2^{l^+}$ 这一个比值。** 这从 $\Delta L=l^++1-\frac{2^{l^+}}{I}-\log_2 I$ 里看不出来（$l^+$ 与 $\log_2 I$ 各自都随 $I$ 变），但代入 $I=2^{l^+}t$ 就现形：

$$\Delta L=l^++1-\frac1t-(l^++\log_2 t)=1-\frac1t-\log_2 t,\qquad t\in(\tfrac12,1].$$

$l^+$ 整个消掉了 —— 一条只有一个变量的曲线，峰在 $t=\ln2$，峰高 $0.086071$。你原来那个「对 $I$ 求导、但 $l^+$ 要固定」的顾虑，在这个写法下自动消失。$I=11$ 的 $t=0.6875$，与 $\ln2=0.6931$ 只差一点，这就是 5.27 那个 $0.086$ 的来历。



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
