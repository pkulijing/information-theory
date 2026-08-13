# 第 1 章 拷问记录

> AI 对照原文逐条核 `RESTATE.md`，每条必须带书页页码作为证据。
> 页码换算：**PDF 页 = 书页 + 12**。

## 单元 A（1.1 节，书页 3-5）

### 主线：一个先入之见，在三处独立现身

在逐条挑之前先说这个，因为它比任何单条都重要。你的复述里有三处措辞，彼此没有关联，却指向同一个预设：

| 处 | 你写的 | 原文（书页 5） |
| - | - | - |
| 概念 3 | System Solution：**尽可能接近**完美的通信 | system solutions can **turn** noisy channels **into reliable** communication channels |
| 概念 5 | Information Theory：编解码机制的**理论上限** | theoretical **limitations and potentials** of such systems |
| 概念 5 | Coding Theory：如何**接近**理论上限 | the creation of **practical** encoding and decoding systems |

三次都把信息论默认成一门「给出限制」的学科：存在一个由信道决定的天花板，实践只能逼近它。**这个框架不是从原文来的，是你带进去的。**

我现在不告诉你它对不对 —— 1.3 节正面处理这件事。**读到那里时请翻回这张表。** 顺带说一句：这个预设在 1948 年之前是学界主流，你和当时的所有人想到一块去了，这不丢人。

### 一、遗漏

**M1. decoder 推断的是两样东西，不只是 $\hat{s}$。**

> 书页 4：The decoder uses the known redundancy introduced by the encoding system to infer **both the original signal $s$ and the added noise**.

你写的是「decoder: 将 $r$ 解码为 $\hat{s}$」。漏掉的那一半不是修辞 —— 1.2 节的 syndrome decoding 走的正是「先解出噪声 $n$，再由 $n$ 反推 $s$」这条路。带着「decoder 就是把 r 变成 ŝ」的图景读过去，会在那里觉得「怎么突然开始算噪声了」。

**M2. 系统方案的代价类型，你没答。**

预览问题 2 问的是「两者各自付出的代价是什么**类型**」。你只答了物理方案（成本递增），系统方案那半空着。

> 书页 5：system solutions can turn noisy channels into reliable communication channels **with the only cost being a computational requirement at the encoder and decoder**.

代价是**算力**，不是钱、不是硬件。这个对比（花钱 vs 花算力）是 1.1 节的落点之一，也是为什么这条路在 1948 年只是个理论、要等到有便宜算力之后才大规模落地。

**M3. $10^{-15}$ 的来路你跳过了。**

> 书页 4：**A useful disk drive would flip no bits at all in its entire lifetime.** If we expect to read and write a gigabyte per day for ten years, we require a bit error probability of the order of $10^{-15}$, or smaller.

你直接给了结论。请自己把这笔账算一遍：1 GB/天 × 10 年 = 多少 bit？要求「整个生命周期一个 bit 都不错」，倒过来是什么量级？——**算完再往下读**，这是本章唯一一次出现的「工程指标 → 数学要求」的翻译，后面所有对 $p_b$ 的讨论都以它为参照系。

**M4. 章首那三件事（书页 3）。**

> In the first half of this book we study how to **measure information content**; we learn how to **compress data**; and we learn how to **communicate perfectly over imperfect communication channels**.

这是全书前半的结构声明，**第 1 章只碰第三件**。漏掉它，你会把后面讲熵、讲压缩的章节当成信道编码的附属品，而它们是三条并列的线。这一条也直接关系到下面的 H1。

**M5. Information theory 的定义少了一半** —— 见上面「主线」表，`potentials` 那一半。

### 二、错误

**E1. BSC 的第二个式子两边写成了同一个东西。**

你写的：

$$p(\text{out}=1 \mid \text{in}=0) = p(\text{out}=1 \mid \text{in}=0) = f$$

右边应为 $p(\text{out}=0 \mid \text{in}=1)$。对照书页 4 figure 1.4 的四个式子。

大概率是笔误，但**这一处笔误恰好抹掉了 "symmetric" 的全部内容** —— 「与 bit 本身是 0 还是 1 无关」这句话，在数学上就是靠这两个式子相等来表达的。写成同一个式子，等于什么都没说。

**E2. $t$ 的描述有歧义。**

你写「$t$: 发送方**通过 channel 传递出**的二进制流」。$t$ 是 encoder 的输出、channel 的**输入**（书页 4 figure 1.6：Encoder → $t$ → Noisy channel → $r$）。「通过 channel 传递出的」中文里更像在说 channel 的输出，那是 $r$。

现在无所谓，但 1.2 节起 $t$ 和 $r$ 会在同一个式子里出现（$r = t + n$），到时候一个字的歧义就是一道推导错。

**E3. Coding theory 的定义是你的推论，不是作者的。**

> 书页 5：Coding theory is concerned with the creation of practical encoding and decoding systems.

原文只说「创造实用的编解码系统」。「接近理论上限」是你加的。实践中常常成立，但作为定义它有个问题：**它预设了上限可达** —— 而那正是待证明的东西。（见「主线」）

### 三、术语正确性幻觉

这一类是自学者的头号陷阱：词用对了，词背后的东西理解错了。本次两条，第二条尤其值得警惕。

**H1. $s$ ——「通过 channel 的 bit 数的极小值」**

术语没错（source message），理解错了。原文（书页 4）只说 encoder 把 source message $s$ 编成 $t$，「adding redundancy to the original message in some way」。**$s$ 就是你要传的东西，没有任何「已经压到极限」的含义。**

你把还没学的 source coding（压缩）塞进了 $s$ 的定义。危害是具体的：如果 $s$ 天然是「极小」的，那 encoder 往上加冗余就成了「把已经最优的东西变差」，你会没法理解为什么压缩和信道编码可以是两件**分开做**的事 —— 而这正是 M4 里那三件事被并列列出的原因。

**H2. 「噪音并不是错误，是 channel 的固有属性」**

这句话听起来很有洞察力，这正是它危险的地方。它把两个不同层级的东西合并了：

| 对象 | 是什么 | 是不是信道的固有属性 |
| - | - | - |
| $f$ | 噪声水平，一个数 | **是** |
| $n$ | 某一次传输实际发生的噪声，一个随机向量 | **不是** —— 每次传输都不同 |

MacKay 从一开始就把 $n$ 当作**可被推断的随机对象**：书页 4 那句「infer both the original signal $s$ and the added noise」里，noise 是 decoder 的推断目标，而「信道的固有属性」是推不出来也不需要推的。1.2 节会把它写成向量、写进 $r = t + n$（模 2 加法）。

**把 $f$ 和 $n$ 分清楚，是本章之后所有推导的地基。** 你现在这句话把它们焊在了一起。

### 四、这条观察比上面所有批评都值钱

> 你写的：「这里似乎有个作者没讲清楚的假设：作者隐含地认为 `len(r) = len(t) = len(noise)`，但实际 channel 的问题可能是会丢掉几个 bit 吧。」

**观察完全正确，而且比你以为的更重要。**

书页 4 figure 1.4 把 BSC 定义成逐符号的条件概率 $P(y \mid x)$ —— 这一笔免费假设掉了：每进一个符号就出一个符号、不增不减，且收发双方对「这是第 $k$ 个符号」有共识。

不是作者没讲清楚，**是作者故意把它挡在门外**。他在书页 187（第 11.8 节 "Errors other than noise"）自己承认了：

> the transmitter's time $t$ and the receiver's time $u$ are assumed to be **perfectly synchronized**. […] The theory of such channels is **incomplete** […] **Not even the capacity of channels with synchronization errors is known** (Levenshtein, 1966; Ferreira et al., 1997)

并且引了他自己的 Davey & MacKay (2001) —— 这是他本人的研究方向。**全书 50 章都活在「完美同步」这个假设里，因为跨出去就是至今未解的问题。**

另有一类介于两者之间的信道：知道某一位丢了、但不知道它原来是 0 还是 1（输出字母表 $\mathcal{A}_Y = \{0, ?, 1\}$）。书页 148（第 9 章）会给出，届时可以回看这里。

这条不是错题，是「读出了作者没说的假设」。这种能力比记住定义值钱得多 —— 留到 `SUMMARY.md` 的收获栏记（`MISTAKES.md` 是复习调度的真源，只收需要重考的错误，不设正面栏）。

### 五、押注核对：你只答了一半

原问题两问：(a) 误码率最低能压到多少；(b) **为了压到那么低，速率要付出什么代价 —— 必须趋近 0，还是可以停在某个大于 0 的值上？**

你答了 (a)（能做到，因为硬盘存在），(b) 空着。

「因为我们有硬盘用」是有效的工程反推，但它绕开了本章真正的悬念。**请现在补押一个数**，写进 `RESTATE.md` 的押注那节：

> 在 $f = 0.1$ 的 BSC 上，要把误码率压到 $10^{-15}$，你觉得速率 $R$（= 每传 1 个信道比特能送出多少信源比特）最高能到多少？

给个具体数字，瞎猜也行。**1.3 节会给出确切答案。** 有没有押过这个数，决定了你读到那里时是「哦」还是「啊？」—— 而后者才是学习信号。

### 小结：进入单元 B 之前请先做三件事

1. 把 M3 那笔账（1 GB/天 × 10 年 → $10^{-15}$）自己算一遍
2. 把押注 (b) 补上，给个具体的 $R$
3. 记住 H2 里那张表：$f$ 是信道的，$n$ 不是 —— 单元 B 一上来就要用

---

## 单元 A 补充核对（对 `RESTATE.md` 更新部分）

**已订正**：E1 的 BSC 公式。其余按「快照不修订」的规矩保持原样 —— 见 `CLAUDE.md`「开发注意事项」新增的两条。

**M3 的账 —— 算式对，结论差了两个数量级。**

$$1024 \times 10^9 \times 8 \times 10 \times 365 \approx 3 \times 10^{16}\ \text{bit}$$

算式没问题。但你写「要求又高了一个数量级」：MacKay 的基准是 $3 \times 10^{13}$ bit（1 GB/天 × 10 年），你的是 $3 \times 10^{16}$ —— 差 **1000 倍，即 3 个数量级**，对应的错误率要求从 $10^{-15}$ 掉到 $10^{-18}$ 量级。

顺带注意余量：$3\times10^{13}$ 对应 $10^{-15}$，中间留了约 30 倍。这不是凑整 —— 要求是「整个生命周期**一个 bit 都不错**」，所以需要 $Np \ll 1$ 而不是 $Np \approx 1$。这个「$\ll$ 而非 $\approx$」的习惯后面会反复用到。

**一处措辞值得分清**：你写「1T 的硬盘（不算很大），10 年不出错」，但算式里 $\times 10 \times 365$ 表明你算的是**每天读写 1 TB、连续 10 年**的吞吐总量 —— 和 MacKay 的建模一致（吞吐量 × 时间），而不是「一块 1 TB 硬盘静置 10 年」。这两件事的物理意义不同：前者考的是读写通道的错误率，后者考的是静态存储的数据保持力。本章讲的是前者。

**押注已登记（1.3 节核对用）**：

> 「我预期传递一个 bit 需要的 bit 不会超过两个，也就是最多一倍的冗余信息。」
> 即 **$R \geq 1/2$**，在 $f = 0.1$ 的 BSC 上、目标误码率 $10^{-15}$ 的前提下。

这是个干净利落的押注，有具体数字、可证伪。读到 1.3 节时回来对。同时请留意它和「主线」那张表的关系 —— 你一边预设「只能逼近天花板」，一边押注 $R$ 能保持在 $1/2$ 这样一个不小的值上。这两个想法能不能同时成立，1.3 节见分晓。

---

## 单元 B（1.2 节 Repetition codes，书页 5-8）

### 零、先答你提的四个问题

这四个都属于「局部的、检索性的」，该答。其中两个直接接回单元 A 的拷问。

#### Q1「$R_N$ 不就是一种 retransmission 么？」

**不是，分界线是有没有反馈信道。**

| | retransmission（ARQ） | $R_N$（前向纠错，FEC） |
| - | - | - |
| 需要接收方回话吗 | **需要** —— 「这块坏了，再发一次」 | 不需要 |
| 何时重发 | **自适应**：只在检测到错误时 | **无条件**：永远发 $N$ 遍 |
| 没出错时的开销 | 零 | 照样 $N$ 倍 |

书页 5 那个括号排除它，**不是人为设限，是物理现实**：磁盘写下去之后没法「重问」过去；DNA 复制没有反馈信道；Galileo 探测器一个来回光时以小时计。这些信道**根本没有回话的余地**，而它们恰恰是书页 3 列的那四个例子里的三个。

你说 ARQ 是现实中最常用的做法 —— 对，TCP 就是。MacKay 排除它是为了让问题变成纯粹的「一次性编码」问题，因为**信道容量这个概念是对单向信道定义的**。

（书外知识，标明来源：对无记忆信道，Shannon 1956 证明了**反馈并不能提高容量** —— 所以「排除 ARQ」在理论上并不损失一般性。书里没讲这条，别去找页码。）

#### Q2「如果我先压缩再传，算 rate 要不要考虑压缩？」

**不要 —— 而且这个「不要」有理论保证，同时它正好接回 H1。**

第 1 章的 rate：分子是信源比特数，分母是信道使用次数。压缩发生在 $s$ **形成之前**，不进这个比值。

书页 146（第 9.1 节 "The big picture"）画了那张图，两层盒子上下叠放、互不干涉：

```
Source coding      Compressor  ←→  Decompressor
Channel coding      Encoder    ←→  Decoder
                          Noisy channel
```

而且第 9 章明说：**"We will assume that the data to be transmitted has been through a good compressor, so the bit stream has no obvious redundancy."**（书页 146）

**这里有个转折值得你停一下**：你在单元 A 把「$s$ 已压缩到极限」写进了 $s$ 的**定义**（H1，判为术语幻觉）。但同一个想法在第 9 章会**作为显式假设回来**。

差别在哪：

- **定义**不可协商，写死在概念里；
- **假设**是被声明出来的、可以在需要时放松的。

第 1 章的 $s$ 是任意的源消息；第 9 章为了干净地谈容量，**显式假设**它已被压缩过。**你的直觉不坏，是位置放错了** —— 把一个（后来确实会出现的）建模假设，提前当成了定义。这比单纯记错要好得多，但也更难自己发现。

#### Q3「$p_b$ 后面会是个深刻的定义吗？」

$p_b$ 本身不深刻。深刻的是**它和另一个错误率的区别** —— 书页 13 会用式 (1.33)(1.34) 同时给出两个定义。

你现在看不出区别是有原因的：Ex 1.2 的解答（书页 16）写的是

$$p_b = p_B = 3f^2(1-f) + f^3 = 3f^2 - 2f^3$$

**对 $R_3$ 这两个量恰好相等**，所以此刻它们看起来是一个东西。单元 C 会撞上它们不相等的情形 —— 到那时再回来看这个等号为什么在这里成立。

#### Q4「Ex 1.3(a) 这不是很显然吗，怎么 show？」

（我按你指的是 Ex 1.3(a) 理解 —— 就是那个二项求和式。）

**是的，它就是显然的，你没有理解错。** (a) 只是脚手架：把「多数表决出错」翻译成「二项分布的尾和」。"Show that" 在这里的意思就是**把它写下来**。

写下来这个动作有用，因为 (c)(d) 要在这个式子上做近似 —— 没有它就没有可近似的对象。MacKay 的 `[3]` 是给整道题打的分，重量全在 (c)（熵函数近似）和 (d)。

### 一、遗漏

**M6. 第三个假设：无记忆性 —— 你用了它，但没把它列为假设。**

你答的两个假设是：等先验、$f < 0.5$。MacKay 在书页 7 的总结看起来也是两个：

> if we assume that **the channel is a binary symmetric channel** and that the two possible source messages 0 and 1 have **equal prior probability**

但 "is a binary symmetric channel" 这一句里**打包了三样东西**：

1. **二元** —— 输入输出字母表都是 $\{0,1\}$
2. **对称** —— 两种翻转概率相等，所以只需一个参数 $f$
3. **无记忆** —— 每个符号**独立地**被翻转

第 3 条就是式 (1.21) 那个连乘：$P(r \mid s) = \prod_{n=1}^{N} P(r_n \mid t_n(s))$。

**而你自己在核心概念 5 里用了它** —— 你写 $P(r=000 \mid s=0) = P(r=0 \mid t=0)^3$，那个**立方**就是无记忆性。用了却没列出来，是最典型的「假设隐身」。

这和你在单元 A 那条好观察（`len(r) = len(t)`）**是同源的**：都是「BSC」这四个朴素的字偷偷塞进来的东西。清点一下，它一口气假设了：**同步、二元、对称、无记忆**。四条里你已经自己抓出一条，这条是第二条。

现实里最常被违反的恰恰是无记忆性 —— 划痕、突发干扰、磁头连续失效都是成片出错。这也是实际系统要用 interleaving（交织）的原因。

**M7. 我问的第二半你没答**：假设不成立时，多数表决还最优吗？

- **先验不均匀**（如 $P(s{=}1) = 0.99$）→ 不最优
- **$f > 0.5$** → 应该**反着**译（顺带想想：$f = 0.5$ 时信道值多少钱？$f = 0.9$ 的信道是不是比 $f = 0.1$ 的差？）
- **无记忆性不成立** → 不最优

第一条给你一分钟自测：$P(s{=}1) = 0.99$、$f = 0.1$，收到 $r = 001$，MAP 译码给出 $\hat{s}$ 是几？

### 二、错误

**E4. 符号冲突：你用 $r$ 表示 reason。**

核心概念 4 里你把贝叶斯定理写成 $P(r \mid o) = \frac{P(o \mid r) P(r)}{P(o)}$，$r$ = reason。但书里 **$r$ 是 received vector**，而且它此后每一页都会出现 —— 你自己在核心概念 5 就用 $r$ 表示接收向量了。同一份文档里两个 $r$。

建议换成 $h$（hypothesis），这也是 MacKay 在第 2、3 章的用法。风扇那个例子很好，保留，只换字母。

（这条属于「写错的字」，可以改 —— 改它不掩盖任何理解错误。）

**E5. Ex 1.3(d) 的归因不准，而且真值你们仨都不是。**

你写：「作者给的低精度的 68（放弃高阶项）和高精度的 60（考虑一个高阶项）」。

对照书页 16 的解答，作者自己给的偏大原因是两条，**都不是「放弃高阶项」**：

> This answer is a little out because the approximation we used **overestimated** $\binom{N}{K}$ and we **did not distinguish between** $\lceil N/2 \rceil$ and $N/2$.

即：① 熵函数近似（式 1.38）把二项式系数**估大了**；② 没区分向上取整。而题干里的 `[Answer: about 60]` 是作者给的粗略正确值，不是「考虑高阶项」算出来的 —— 那个 60 和 68 是**同一道题的两个精度**，但精度差的来源是近似的系统偏差，不是取几阶。

**真值我直接算了**（$f = 0.1$，$p_b(N) = \sum_{n=(N+1)/2}^{N} \binom{N}{n} f^n (1-f)^{N-n}$）：

| $N$ | $p_b$ | |
| - | - | - |
| 59 | $3.1 \times 10^{-15}$ | |
| 61 | $1.1 \times 10^{-15}$ | |
| **63** | $3.9 \times 10^{-16}$ | ← 首个 $\leq 10^{-15}$ |
| 65 | $1.4 \times 10^{-16}$ | |

**精确答案是 $N = 63$。** 于是三个数排下来：

| 来源 | 值 | 相对真值 63 |
| - | - | - |
| 作者题干 | about 60 | 偏小 |
| 作者解答的熵函数近似 | 68 | 偏大（他自己说明了原因） |
| **你的「极限思想」** | **65** | **最接近** |

**你的近似方法比作者的熵函数近似更准。** 这大概率是因为你避开了式 (1.38) 那个系统性高估。这是本单元最有价值的发现 —— 但**我没法帮你确认为什么**，因为推导在纸上。这就引出下一条。

### 三、流程问题：习题必须落到仓库里

> 「两道习题我都直接写在纸上了，就不再打一遍了」

这在第 4 步是个真问题，两个后果：

1. **第 6 步复习会没有靶子。** `MISTAKES.md` 是复习调度的唯一真源，而错题只能从做题记录里提。纸上的东西下周就找不到了。
2. **E5 就是现成的实例。** 你做出了一个比作者更准的近似，这是本轮最值钱的产出之一，而我核不了。

不要求誊抄全部推导（成本太高、收益低）。`EXERCISES.md` 只记三样：

- **最终结果**（一行）
- **关键转折** —— 推导里那个「想到了就通、想不到就卡住」的步骤（你的「极限思想」正是这种）
- **与作者解答的差异** —— 哪里不一样、你认为为什么

纸上的推导拍张照丢 `assets/` 即可。这条已写进 `CLAUDE.md`。

### 四、值得肯定的两处

**G2. 你没因为 $R_{60}$ 就改押注 —— 这个推理形式是对的。**

> 「这效率远低于我考虑的 rate = 1/2，其实就说明 $R_N$ 实在不是一个好的 code. 我没觉得我押错了，$R_N$ 显然是个 hello world」

**一个笨方案的失败，不能证明所有方案都失败** —— 这一步站得住，很多人在这里会动摇。至于结论对不对，1.3 节见分晓。我只提示：你现在的立场是「存在更好的码」，而 1.3 节要处理的问题比这个更尖锐。

**G3.「你在干什么」那个感觉，值得命名。**

> 「每一步的数学推理我都看懂了，但到最后突然想问：你在干什么？」

MacKay 在书页 6 那一页做的**不是证明结论**（结论显然到他自己都说 "at the risk of explaining the obvious"），而是**装配一台机器**：把「译码」翻译成「推断」。这台机器的模式固定六步：

1. 写出后验 $P(s \mid r)$
2. Bayes 拆成 prior × likelihood（式 1.18-1.20）
3. 假设 prior 均匀 → 退化成最大似然
4. 用信道无记忆性因子化（式 1.21）
5. 取比值（式 1.23）
6. 读出一个可执行的判据

在 $R_3$ 上，这台机器吐出来的是「多数表决」—— 显然到不值一提。但**同一台机器**后面会吐出一点也不显然的东西。作者故意挑最简单的例子把机器拆开给你看，正是因为**这时候结论已知，你可以专心看机器怎么转**。

所以「想不到怎么做这个证明」是正常的：你想不到的不是这个证明，是这套模式。第 2、3 章会正式教它。

### 五、小结

- $n = r - t$ ✓ —— 顺带：模 2 下 $-1 \equiv 1$，所以 $n = r - t = r + t$，加减同一（书页 5「the binary algebra in which 1+1=0」）
- rate 定义 ✓、问题 2 的代价分析 ✓（对应书页 8「we would need three of the original noisy gigabyte disk drives」）
- likelihood ratio 的计算 ✓ 全对，$\gamma^{-3}$ 与书页 6 表 1.9 一致

进单元 C 之前：

1. 把 Ex 1.2 / 1.3 按「结果 + 关键转折 + 与作者的差异」补进 `EXERCISES.md`，重点写清你的「极限思想」是什么
2. 做 M7 那道一分钟自测（$P(s{=}1)=0.99$、$f=0.1$、$r=001$）
3. 记住 BSC 四件套：同步、二元、对称、无记忆 —— 你已自己抓出两条

## 单元 C（1.2 节 Hamming code 部分，书页 9-13）

### 主线：你标记的五个「不懂」，答案全在你滑过去的那两页上

`RESTATE.md` 1.3 节里有五处自我标记：

| # | 你的原话 | 在原文哪里 |
| - | - | - |
| 5 | generator matrix「不太清楚这样做的必要性」 | **书页 10** 第一段 |
| 6 | parity check matrix「不太理解矩阵化的必要性」 | **书页 12** 式 (1.29)-(1.32) |
| 7 | syndrome decoding「不太理解矩阵化的必要性」 | 同上 |
| 7 | 「Maximum likelihood decoder 为什么是 maximum likelihood 的？」 | **书页 10** 第二段 + **书页 11** 倒数第二段 |
| 问题 2 | 「有一些更深层次的东西我没有理解」 | **书页 12** 式 (1.32) |

**五个答案集中在书页 10-12，而且都在同一类段落里：MacKay 用灰底方框排的「一般性小节」**（`General view of decoding for linear codes: syndrome decoding`、`Summary of the (7, 4) Hamming code's properties`，以及矩阵那两段）。

对照你的复述：三个圆的图记得**极其准确**（谁在几个圆里、哪三位是校验位、parity 怎么算，一处不差），而这几段一般性陈述在复述里只剩三句「我不理解矩阵化的必要性」。

**这不是理解力问题，是注意力分配问题。** 你在「具体的、画得出来的东西」上停留充分，在「一般性的、只有一句话的陈述」上滑过去了。代价在做题时立刻兑现 —— 下面「遗漏」一节里的每一条，你后来都用枚举法重造了一遍。

### 一、遗漏

#### E1. 书页 9 表 1.14 印着全部 16 个码字 —— 那就是 Ex 1.7 的答案

Table 1.14 把 $2^4 = 16$ 个码字整整齐齐列了出来（$s \to t$ 四列）。你在 Ex 1.7 里对着三个圆分类讨论、痛苦枚举出来的那 16 个向量，**逐字就是这张表**。

复述里你写「codeword: t 的可能值的字典……一共 16 个」，说明你看见了这张表；但四页之后做 1.7 时没把它认出来 —— 因为那里问的是「噪声向量」，你没意识到那是同一个集合（这条已入 `MISTAKES.md`）。

#### E2. 书页 11：「任意两位错 → 译码后必含三个错」

原文最后一段的原话：

> If we use the optimal decoding algorithm, **any two-bit error pattern will lead to a decoded seven-bit vector that contains three errors.**

图 1.15(e)(e′) 画的就是这件事（$r_3$、$r_7$ 被翻，syndrome 110，译码器再翻 $r_2$）。

**这是 Ex 1.6(b) 的第 1、2 步，原文直接给了。** 我在 `EXERCISES.md` 判卷里把「错误图样重量恒为 3」当成要推的东西讲，说清楚：**「恒为 3」是书页 11 白纸黑字，需要自己想的只有「为什么七位均摊」**（那部分在书页 18-19 的解答里，MacKay 用行变换证的）。两句相加就是 $\frac37 p_B$。你两句都没用上，所以只能数。

#### E3. 书页 12：完美码 —— 这是你「8:1 压缩比」那个 8 的真正含义

> **Every possible received vector of length 7 bits is either a codeword, or it's one flip away from a codeword.**
>
> Since there are three parity constraints ... there are $2\times2\times2 = 8$ distinct syndromes ... seven non-zero syndromes – one for each of the one-bit error patterns – and the all-zero syndrome.

$$\underbrace{16}_{\text{码字}} \times \underbrace{(1 + 7)}_{\text{每个码字的势力范围}} = 128 = 2^7 \quad\text{—— 不重不漏}$$

七维二元空间被 16 个半径为 1 的球**恰好铺满**，这叫**完美码**（perfect code）。你在问题 1 里算出的 $128/16 = 8$ 就是这个 8，但读成了「压缩比」（见下方 W3）。

#### E4. 书页 10：G 的行是四个基向量 —— 这是「矩阵化的必要性」的正面回答

> The rows of the generator matrix (1.28) can be viewed as **defining four basis vectors lying in a seven-dimensional binary space.** The sixteen codewords are obtained by making **all possible linear combinations** of these vectors.

一句话把「16 个码字」从**一张需要背的表**变成了**一个四维子空间**。你连问三次「矩阵化的必要性」，答案就在 $G$ 那一页的下一段。

具体兑现：Ex 1.6(b) 里「$e = \hat t + t$ 是码字」用的是子空间对加法封闭；Ex 1.7 里「16 = $2^{7-3}$」用的是维数；这两件事在「一张 16 行的表」里都不存在。

#### E5. 书页 12 式 (1.32)：$Hn = z$，且明说解它的算法就叫 maximum-likelihood decoder

> Since the received vector r is given by $r = G^Ts + n$, the syndrome-decoding problem is to find **the most probable noise vector n satisfying the equation $Hn = z$**. (1.32)
> A decoding algorithm that solves this problem is called a **maximum-likelihood decoder**.

这一段就印在 **Ex 1.4 的正上方**（Ex 1.4 在书页 12）。你做完了紧挨着它的 Ex 1.4，却在两页后的 Ex 1.7 里从头枚举。

#### E6. rate $R = 4/7$ —— 复述通篇没提

书页 13：「But notice that **the Hamming code communicates at a greater rate, $R = 4/7$**.」

这句是整个 1.2 节后半的**唯一目的**。$R_3$ 与 Hamming 的 $p_B$ 都是 $O(f^2)$（书页 13 明说 "This probability scales as $O(f^2)$, as did the probability of error for the repetition code $R_3$"）—— **错误率同阶，rate 从 $1/3$ 提到 $4/7$，这才是 Hamming 码存在的理由**。

你单元 B 押注「传一个 bit 不超过两个 bit」，$4/7$ 是本章第一个逼近你押注的码（$1/R = 1.75 < 2$）。复述里没提 rate，所以也没把这次押注核对接上。

#### E7. 书页 13 图 1.17：约 7% 的译码比特出错，且**错误是相关的**

> About 7% of the decoded bits are in error. Notice that **the errors are correlated: often two or three successive decoded bits are flipped.**

这是 E2 的视觉形态 —— 「一次块错必带三个位错」在图像上就表现为成簇的坏点。$f = 10\%$ 输入、$p_b \approx 7\%$ 输出：**Hamming 码在 $f=0.1$ 时几乎没改善错误率，改善的是 rate**。这个数字很值得记住，它是「$21f^2$ 只在 $f$ 小时才是好消息」的实证。

#### E8. 书页 10 明确列了最优译码器的两个前提

> If we assume that (i) **the channel is a binary symmetric channel** and that (ii) **all source vectors are equiprobable**, then the optimal decoder identifies the source vector $s$ whose encoding $t(s)$ differs from $r$ in the fewest bits.

**与单元 B 的两个假设是同一对**（等先验 + BSC 四件套）。你在单元 B 被拷问后已经把这对假设想透了（见你自己的「反思」第 2、3 条），这里 MacKay 又原样用了一次，复述里没有点出来。

### 二、错误

#### W1. 核心概念 4 的「最小距离 3」论证有洞，而且洞恰好在最紧的那一档

你的论证：

> 原始的 4 个 bit 都被至少两个圆共享，所以前四位中只要有一个 bit 不一致，就会造成至少两个（3 会造成 3 个）parity check bit 不一致，从而至少有 3 个不一致。

这只覆盖了「两个源字差 **1** 位」的情形。差 2、3、4 位时，各位引起的 parity 变化**会互相抵消**，你的下界不成立。

最紧的那个例子就在书页 9 表 1.14 里：$s = 1101 \to t = 1101000$。

- 源比特差 3 位（1、2、4）
- 校验位 **一位都没差**（000）—— 三个圆的违反全部两两抵消了
- 总距离恰好 3

按你的理由，这里应该「至少两个 parity 不一致」，实际是 **0 个**。结论（$d_{\min}=3$）对，理由在最关键的一档失效。

**正确路线又是线性性**：码是子空间 $\Rightarrow$ 任意两码字之差仍是码字 $\Rightarrow$ **最小距离 = 最小非零码字的重量**。于是不必考虑 $\binom{16}{2} = 120$ 对，只要扫表 1.14 的 15 个非零码字，最小重量是 3，完。

（重量分布 $\{0{:}1,\ 3{:}7,\ 4{:}7,\ 7{:}1\}$ —— 这正是 Ex 1.6(b) 里那 7 个重-3 码字。**同一张表第三次派上用场**。）

#### W2. 问题 1：「压缩成了 16 个，8:1 的压缩比」—— 方向反了，而且是同一个先入之见第二次现身

encoder 做的是 $4 \to 7$ 的**扩张**：用 7 个比特去承载本来 4 个比特就够的信息。$2^7 = 128$ 个七位串里只有 16 个是码字，这不是压缩比，是**冗余度**；那个 8 的正确含义见 E3（每个码字拥有 $1+7=8$ 个向量）。

你后半句「信息并没有丢失」**是对的** —— 但它回答的是「会不会丢信息」，而不是「这 7 个比特里有多少是新信息」。答案是：**0 个**。三个校验位是前四位的确定函数，不携带任何独立信息；它们买的是**距离**，不是信息量。

**要紧的是这个词第二次出现了。** `MISTAKES.md` 第 1 条记的就是单元 A 把 $s$ 理解成「已压缩到极限的最小表示」。书页 3 把全书前半分成三件并列的事（measure / compress / communicate），第 1 章只做第三件；「压缩」在本书是 Part I 的专名。**同一个错误换了个位置又来了一次，说明它没被清掉，只是被承认了。**

#### W3. 核心概念 8：$p_b$ 是**期望**，不是「某个具体 bit 出错的概率」

你写：

> 后者更小，因为只要有一个 bit 出错就会对前者有贡献，而后者关注的是某一个具体的 bit。

结论 $p_b \le p_B$ 对，但错过了式 (1.34) 的要害。书页 13：

$$p_B = P(\hat s \ne s), \qquad p_b = \frac{1}{K}\sum_{k=1}^{K} P(\hat s_k \ne s_k)$$

右边是 **K 个位各自出错概率的平均**，等价地 $p_b = \frac{1}{K}\,\mathbb{E}[\text{一块里错掉的源比特数}]$ —— **一个期望除以 K**。而 $p_B$ 是「至少错一位」的**概率**。$p_b \le p_B$ 的严格来源是 $\mathbb{E}[\#] \le K \cdot P(\# \ge 1)$，取等当且仅当「一旦出错就全错」。

为什么这个区别要紧：**Ex 1.6(b) 的 $\frac{3}{7}$ 就是这个期望**（每次块错平均错 3 位，摊到 7 位上）。如果 $p_b$ 只是「某个具体 bit 出错的概率」，$p_b = \frac37 p_B$ 这一步根本写不出来 —— 它需要「平均错几位」这个量存在。你在做题时实际用的是期望的读法（数了 21 个图样里每位出现几次），在复述时用的是概率的读法。**两处不一致，说明这个定义还没定型。**

顺带：$R_3$ 处二者相等（`EXERCISES.md` Ex 1.2 判卷）正是「取等条件」的平凡情形 —— $K=1$ 时「至少错一位」和「错的位数」是同一件事。

#### W4. 小处

- **核心概念 1**「显然 N > K」：书页 9 是 "**To add redundancy, we make** N greater than K" —— 这是为了加冗余而**做出的选择**，不是逻辑上的显然。$N=K$ 的块码合法（rate 1，零纠错力）。
- **核心概念 4**「codeword: t 的可能值的字典」：codeword 指**单个**码字，那本「字典」（全体 16 个）叫 **code**。书页 9 表 1.14 的标题是 "The sixteen codewords $\{t\}$"。

### 三、术语正确性幻觉

#### T1. 「parity check bits（**极性**检查 bit）」—— 译名错了

**parity 是奇偶性，不是极性**（极性 = polarity，指符号 / 方向，是完全不同的对象）。书页 9：

> the parity within each circle is even: ... it is **0 if the sum of those bits is even, and 1 if the sum is odd**

「奇偶校验位」是标准中译。要紧的是：**parity check 的全部内容就是「模 2 求和是否为 0」**，「极性」这个词把这层含义整个抹掉了。

值得注意的是**你在别处自己写对了** —— 核心概念 6：「一个圆里的数加起来一定是偶数（二进制就是 0）」。所以是译名错、理解对。但译名要用一整本书，现在改成本最低。

#### T2. 「maximum likelihood」—— 你问对了问题，但没接上单元 B 已经拿到的答案

你在核心概念 7 问：「Maximum likelihood decoder 为什么是 maximum likelihood 的？」**这是本节唯一一处真正的概念性追问，问得很好。** 原文答案分两处：

- **书页 11**：「any other noise pattern that has the same syndrome must be **less probable** because it involves a **larger number of noise events**」—— 即 $P(n) = f^{|n|}(1-f)^{N-|n|}$ 随 $|n|$ 单调递减（$f<1/2$），所以「最轻」＝「最像」。
- **书页 12** 式 (1.32) 后：解 $Hn = z$ 中最可能的 $n$ 的算法，**定义上**就叫 maximum-likelihood decoder。

但幻觉在这里：**它凭什么叫「likelihood」而不是「posterior」？** 书页 10 那句前提给了答案 —— "assume ... **all source vectors are equiprobable**"。**先验均匀，后验比才退化成似然比。**

这正是你在单元 B 反思第 2 条里自己纠正过的那件事（「作者求的是后验概率的比值，只是因为先验均匀才退化成似然比」）。**同一个陷阱在单元 C 原样重现，你没认出来。** 判据：以后每见到 "maximum likelihood" 四个字，先找先验假设在哪一句。

### 四、值得肯定

1. **问题 2 完全正确，而且你主动标注了「答对的方式跟作者不太一样，有更深层次的东西我没理解」。** 这个自我标注是本单元最有价值的产出 —— 多数人做对就翻页了。上面整节拷问能成立，是因为你先把这个标记打了出来。
2. **Ex 1.4 的一行矩阵证明** $HG^T = [P\ I_3][I_4\ P]^T = P + P = 0$ —— 干净、正确，而且是你**唯一一次主动用矩阵**。
3. **Ex 1.6(b) 与 1.7 的枚举虽笨，但零错误** —— 21 个图样、16 个码字，一个不多一个不少（我都穷举核过）。笨办法做到零错误本身是能力。
4. **核心概念 4 试图去证「至少差三位」而不是背下来**。虽然有洞（W1），但「看到一个断言就想找理由」的反射比结论重要得多。

### 五、小结：进入单元 D 之前的三件事

1. **回到书页 10-12 重读那三段灰底方框**（`General view of decoding for linear codes`、$G$ 的基向量那段、`Summary of the (7,4) Hamming code's properties`）。不用重读三个圆的部分 —— 那部分你记得比书还清楚。**这次只读一般性陈述。**
2. **一分钟自测**（不许翻书）：
   - $2^7 = 128$，码字 16 个，为什么 $128/16 = 8$ 不是巧合？
   - $p_b$ 和 $p_B$，哪个是期望、哪个是概率？
   - "maximum likelihood" 名字里那个 likelihood，靠哪条假设才名副其实？
3. **把「压缩」这个词从第 1 章的词汇表里划掉。** 本章只做 communicate，不做 compress（书页 3）。它已经害你两次了。
