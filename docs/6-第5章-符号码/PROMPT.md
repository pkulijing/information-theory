# PROMPT · 第 5 章 Symbol Codes

> 来源：人类自由描述「开始读第五章」（无对应 issue）
> 档位：**精读档**（依据 [docs/DEVTREE.md](../DEVTREE.md)，剑桥课收录，一句话描述为「Kraft 不等式、Huffman」）

## 背景

第 4 章证出了「能压到多小」：允许 $\delta$ 的失败概率后，每符号的本质比特量收敛到 $H(X)$。但那个证明用的是**定长分块码**，$N$ 要很大、而且**有损**。

第 5 章开始换一条路：**每次只编一个符号，码字长度可变，且完全无损。**

### 作者自己怎么说这一章

`About Chapter 5`（书页 90）原文：

> "We thus verified the possibility of data compression, but the block coding defined in the proof did not give a practical algorithm. In this chapter and the next, we study practical data compression algorithms."

同页还给了一个贯穿本章的比喻：

> "Imagine a rubber glove filled with water. If we compress two fingers of the glove, some other part of the glove has to expand, because the total volume of water is constant. (Water is essentially incompressible.) Similarly, when we shorten the codewords for some outcomes, there must be other codewords that get longer, if the scheme is not lossy. In this chapter we will discover the information-theoretic equivalent of water volume."

**「水的体积」是什么，就是本章第一个单元要给出的东西。**

章首页（书页 91）把本章拆成三个问题，本轮的两个阅读单元正对着它们：

> - "**What are the implications if a symbol code is lossless?** If some codewords are shortened, by how much do other codewords have to be lengthened?"
> - "**Making compression practical.** How can we ensure that a symbol code is easy to decode?"
> - "**Optimal symbol codes.** How should we assign codelengths to achieve the best compression, and what is the best achievable compression?"

以及本章要证的定理（书页 91，与第 4 章的 Theorem 4.1 是一对）：

> "**Source coding theorem (symbol codes).** There exists a variable-length encoding $C$ of an ensemble $X$ such that the average length of an encoded symbol, $L(C,X)$, satisfies $L(C,X) \in [H(X), H(X)+1)$."

### 前置条件已满足

`About Chapter 5`（书页 90）开列的前置只有一条：

> "Before reading Chapter 5, you should have worked on **exercise 2.26** (p.37)."

Ex 2.26（证 $D_{\mathrm{KL}}(P\|Q)\ge 0$ 及取等条件）**已在 round 2 做过并判卷**（见 `docs/2-第2章-概率熵与推断/EXERCISES.md`）。它不是装饰性前置：§5.3 证「$L\ge H$」用的就是 Gibbs 不等式，§5.4 更把「用错码长要多付多少比特」直接写成 $D_{\mathrm{KL}}(p\|q)$（式 5.23）。

同页还补了一条记号约定，本章的定理陈述要用：$x\in[1,2)$ 表示 $x\ge 1$ 且 $x<2$；$x\in(1,2]$ 表示 $x>1$ 且 $x\le 2$。

### 与第 4 章的对照

这两章是同一个定理的两种形态，**放在一起看比分开看清楚得多**：

| | 第 4 章 | 第 5 章 |
| - | - | - |
| 编码对象 | 一整块 $N$ 个符号 $x\in\mathcal{A}_X^N$ | **一个符号** $x\in\mathcal{A}_X$ |
| 码字长度 | 定长 | **变长** |
| 有损吗 | **有损**（失败概率 $\delta$） | **无损**（唯一可译） |
| 代价在哪 | 失败概率 $\delta$，且 $N$ 要大 | 每符号最多多花 **1 bit**；且有些文件会**变长** |
| 结论 | $\frac1N H_\delta(X^N)\to H(X)$（Theorem 4.1） | $H(X)\le L(C,X)<H(X)+1$（Theorem 5.1） |
| 工具 | 典型集、AEP | **Kraft 不等式**、Gibbs 不等式、Huffman 算法 |

第 4 章 §4.2 曾指出无损压缩的两条出路（有损 / 无损但有些文件变长），并说另一条「留到后面几章」。**第 5 章就是那另一条。**

### 三条主线

1. **无损这个要求本身值多少钱**（§5.1-§5.2）—— 从符号码、扩展码、唯一可译、前缀码这一串定义出发，得到 **Kraft 不等式** $\sum_i 2^{-l_i}\le 1$（式 5.9）：码长不是可以随便挑的，它们花的是同一份预算，缩短一个必须拉长另一个（这就是「橡胶手套里的水」）。附带两个结论：取等叫**完备码**；以及 Kraft-McMillan 的**两个方向**——满足不等式就存在具有这组长度的前缀码（Kraft），唯一可译就必须满足不等式（McMillan 1956）。所以**限定只用前缀码不损失任何性能**。
2. **把概率放回来之后，最优码长是什么**（§5.3-§5.4）—— 下界 $L(C,X)\ge H(X)$，取等当且仅当 $l_i=\log_2\frac1{p_i}$（式 5.17）；反过来，**任何一组码长都隐式地定义了一个概率分布** $q_i=2^{-l_i}/z$（式 5.18），用错码长多付的比特数正好是 $D_{\mathrm{KL}}(p\|q)$（式 5.23）。上界靠 $l_i=\lceil\log_2\frac1{p_i}\rceil$ 构造，得到 Theorem 5.1。
3. **最优符号码怎么造出来，以及它为什么仍然不够用**（§5.5-§5.6）—— **Huffman 算法**（Algorithm 5.4，书页 99）从叶子往根反着建树，$|\mathcal{A}_X|-1$ 步给出最优前缀码；但 §5.6 列了它的两条硬伤：**系综会变**（Huffman 码不擅长自适应），以及那个「无害相貌」的 **extra bit**（每符号 0 到 1 比特的开销，当 $H$ 本身只有 1 bit 甚至更小时，开销会主导文件长度）。作者的结论很不客气：

   > "Huffman codes, therefore, although widely trumpeted as 'optimal', have many defects for practical purposes. They are optimal symbol codes, but for practical purposes we don't want a symbol code."（书页 101）

   出路是第 6 章的算术编码。

### 一个容易被跳过的反例

§5.5 末尾的 Example 5.18（书页 100）：一个 7 符号系综，**自顶向下的贪心二分法**给出期望长度 2.53，Huffman 给出 1.97。这直接反驳了第 4 章建立起来的直觉——「每一步都尽量等概率二分」看着像最优，其实不是。表 5.7 就在页边把两个码并排印着。

### 对当代 AI 的落点

- $q_i=2^{-l_i}/z$ 与 $L=H+D_{\mathrm{KL}}(p\|q)$ 是「**压缩即建模**」的最干净表述：**一个编码器就是一个概率模型**，它压得多差，正好等于它的模型与真实分布的 KL 距离。这也是「用压缩率评估语言模型」这类做法的原始出处。
- cross-entropy loss 就是式 (5.23) 左边那个 $L$：$\sum_i p_i\log\frac1{q_i}$ = 用模型 $q$ 编码真实分布 $p$ 的平均码长。**训练一个语言模型 = 训练一个更短的编码器。**
- «extra bit» 那一节（书页 101）解释了为什么现代压缩器（以及 LLM 驱动的压缩）不用符号码：当每符号熵低到 1 bit 以下，「每符号至少 1 bit」的下限就是致命伤。
- Kraft 不等式是「码长预算」的守恒律，在后面的信道编码、以及 MDL / 贝叶斯模型比较（Ch 28）里反复出现。

## 目标

1. **知识目标**
   - 分清四个层层收紧的概念：**符号码 → 唯一可译 → 前缀码 → 完备码**，能各举一个「是前者不是后者」的例子（书里 $C_0$ 到 $C_6$ 七个码正好铺满这些格子）
   - 能陈述 Kraft 不等式，并说清 Kraft 与 McMillan 各证了哪个方向；能复述式 (5.10)-(5.12) 那个 $S^N\le l_{\max}N$ 的证明是怎么把「唯一可译」这个条件用上的
   - 说清 $q_i\equiv 2^{-l_i}/z$（式 5.18）这个「隐式概率」在说什么，以及为什么 $L(C,X)=H(X)+D_{\mathrm{KL}}(p\|q)$（式 5.23）
   - 能陈述 Theorem 5.1 并复述它的构造性证明（$l_i=\lceil\log_2\frac1{p_i}\rceil$ 要验两件事：Kraft 成立、以及 $L<H+1$）
   - 能手动跑 Huffman 算法，并说清它与「自顶向下贪心等概率二分」的区别（Example 5.18）
   - 说清 Huffman 码的两条缺陷各自是什么，以及为什么「拿它压 $X^N$ 分块」只是权宜之计
2. **能力目标**
   - 拿到一组码字，能判断它是否唯一可译 / 是否前缀 / 是否完备（Ex 5.19、5.20）
   - 拿到一个分布，能造出 Huffman 码并算出 $L$ 与 $H$ 的差（Ex 5.21、5.26、5.27）
3. **流程目标**
   - 本章是**第一个自然带实现的章**（Kraft 检验、Huffman 构造都是几十行代码）。但 MacKay 没给本章标任何 `C` 题——第 5 步做不做、做什么，是本轮要拍板的事（见 `PLAN.md` §4）
   - 检验「作者用一句话开列的模糊前置」（`About Chapter 6` 的 "most of the exercises"）能不能当扩题单的外部证据用，以及该扩到什么程度（见 `PLAN.md` §1）

## 范围

### 读

**书页 90-101**（PDF 102-113），即 `About Chapter 5` + 章首页 + §5.1-§5.6。

- §5.7 Summary（书页 102）**留到闭卷复述写完之后再读**，当自我对照用——它本身就是一份压缩版的复述，先读等于拿到答案（理由见 `PLAN.md` §2 刹车点表）
- §5.8 Exercises（书页 102-104）按题单做；§5.9 Solutions（书页 104-108）只在判卷时按题查阅

切成 **2 个阅读单元**（细节见 `PLAN.md` §2）：

| 单元 | 范围 | 论点 |
| - | - | - |
| **A** | `About Ch5` + 章首页 + §5.1 + §5.2（书页 90-97 上段） | 无损这个要求给码长施加了一份**固定预算** $\sum_i 2^{-l_i}\le 1$；而这份预算下最好用的码（前缀码）不损失任何性能 |
| **B** | §5.3 + §5.4 + §5.5 + §5.6（书页 97-101） | 把概率放回来：最优码长就是 Shannon 信息量，期望长度落在 $[H,H+1)$；Huffman 构造性地取到最优——但符号码这个形式本身有拆不掉的开销 |

### 做

**本章 18 道题，6 道老鼠、10 道 ▷、2 道无标记，`C` 题 0 道。本轮做 16 道**（6 🐭 + 10 ▷），三档划分见 `PLAN.md` §1。

内嵌在正文里的有 3 道（Ex 5.8 书页 93、Ex 5.14 书页 95、Ex 5.16 书页 99），其余 15 道集中在 §5.8。

### 实现

**本章 `C` 题为 0**，与第 3、4 章同样没有作者给的现成题源。但本章与那两章有实质区别：Kraft 检验与 Huffman 构造是**可直接落成代码的算法**，而且 Ex 5.21 要求对 $X^2/X^3/X^4$ 各造一次 Huffman 码（$X^4$ 是 16 个符号），手算量不小。**本轮建 `src/itila/symbol_codes/`**（方案 B），方案与取舍见 `PLAN.md` §4。

## 约束

- **铁律照旧**：每一轮交互人类先输出，AI 才能输出。第 0 步只给地图与问题，不讲内容；`RESTATE.md` 100% 人类手写。
- **§5.7 Summary 不算在裸读范围内。** 它是作者版的复述，读完 §5.6 就合上，写完自己的复述再回去对。
- 引用原书必须给页码，不得凭记忆复述 MacKay 的解法。**本章 18 道题里有 8 道没有作者解答**（见 `PLAN.md` §7 风险 2），这些题的判卷是 AI 的独立推导，会在 `EXERCISES.md` 里逐题标出。
- 文档一律中文，公式用 MathJax LaTeX，中英文之间加空格。

## 待确认项（开轮 2026-08-31 已全部拍板）

1. **做题范围** → 取**选项 B，共 16 道**（6 道 🐭 + 10 道 ▷）。依据是 `About Chapter 6`（书页 109）的 "you should have read the previous chapter and worked on **most of the exercises in it**"，扩到「老鼠 ∪ ▷」这条自然边界为止；无标记的 5.16 / 5.23 不做。详见 `PLAN.md` §1
2. **第 5 步实现** → 取**方案 B**，建 `src/itila/symbol_codes/`（Kraft 检验 / 前缀码与唯一可译判定 / Huffman / $X^N$ 扩展系综），九组测试用例的期望值全部取自书上印出的数。**代码不得先于手算**。详见 `PLAN.md` §4
3. **issue #5（末位半单位容差 helper 抽公共位置）** → **本轮做掉**，抽到 `tests/conftest.py`，收尾 commit 写 `Closes #5`
