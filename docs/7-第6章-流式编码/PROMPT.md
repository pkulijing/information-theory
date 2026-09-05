# PROMPT · 第 6 章 Stream Codes

> 来源：人类自由描述「开始阅读第六章」（无对应 issue）
> 档位：**精读档**（依据 [docs/DEVTREE.md](../DEVTREE.md)，剑桥课收录，一句话描述为「算术编码，实现价值高」）

## 背景

第 5 章的结论是一句很不客气的话（书页 101）：

> "Huffman codes, therefore, although widely trumpeted as 'optimal', have many defects for practical purposes. They are optimal symbol codes, but for practical purposes **we don't want a symbol code**."

**符号码这个形式本身有拆不掉的开销**：每个源符号至少要吐一个比特，而码长必须是整数，于是每符号会多付 0 到 1 个比特。当源本身的熵只有 0.08 bit（例如 99% 的 0 和 1% 的 1）时，这个开销是压缩率的十几倍。第 5 章给出的唯一出路是把源分块，但那要求把所有块序列的概率都算出来，代价随块长指数爆炸。

第 6 章换掉的正是「符号码」这个形式。章首页（书页 110）原文：

> "In this chapter we discuss two data compression schemes.
> **Arithmetic coding** is a beautiful method that goes hand in hand with the philosophy that compression of data from a source entails probabilistic modelling of that source. As of 1999, the best compression methods for text files use arithmetic coding, and several state-of-the-art image compression systems use it too.
> **Lempel–Ziv coding** is a 'universal' method, designed under the philosophy that we would like a single compression algorithm that will do a reasonable job for any source."

**两种方案的哲学是相反的**：一个把建模摆到台面上（模型给概率，编码器只管把概率变成比特），另一个干脆不提概率模型（"There is no separation between modelling and coding, and no opportunity for explicit modelling."，书页 119）。这一章的价值有一半在于把它们并排放着看。

### 作者自己怎么说前置

`About Chapter 6`（书页 109）全文只有两句：

> "Before reading Chapter 6, you should have read the previous chapter and worked on most of the exercises in it.
> We'll also make use of some Bayesian modelling ideas that arrived in the vicinity of **exercise 2.8 (p.30)**."

两条前置都已满足：

- 第 5 章已在 round 6 走完 0-4 步，16 道题全判（见 `docs/6-第5章-符号码/EXERCISES.md`）
- Ex 2.8 那个模型（弯币、$p_a$ 未知、均匀先验）在 round 2 做过；§3.2 又推过一次，得到的正是 **Laplace 规则** $P_L(a\mid\cdot)=\frac{F_a+1}{F_a+F_b+2}$。第 6 章书页 116-117 会把它原样搬来当算术编码的预测模型 —— 也就是说，**round 2 与 round 4 的贝叶斯推断这条线，在这一章第一次接到压缩这条线上。**

### 与前三章的关系

第 6 章的 §6.6（书页 122-123）是作者亲手写的**三章合一总结**，把 Ch4 / Ch5 / Ch6 的三类码摆在一起：

| | 定长分块码（Ch 4） | 符号码（Ch 5） | 流式码（Ch 6） |
| - | - | - | - |
| 编码单位 | 定长的 $N$ 个符号 | 一个源符号 | **不切块，整条流** |
| 每符号最少几比特 | $\approx H$ | **至少 1** | **可以远小于 1** |
| 无损吗 | 否（失败概率 $\delta$） | 是 | 是 |
| 与熵的差距 | $\to H$（需 $N$ 大） | $[H,\,H+1)$ 每符号 | **整条消息总共不超 2 bit**（Ex 6.1） |
| 模型在哪 | 隐含在典型集里 | 隐含在码长里（$q_i=2^{-l_i}/z$） | **显式，且可逐符号变** |

「每符号 1 bit」→「整条消息 2 bit」这个量级的跳变，是本章的核心结果。

### 对当代 AI 的落点

- **算术编码是「压缩即建模」这句口号唯一完整兑现的地方**。第 5 章给出的 $L=H+D_{\mathrm{KL}}(p\|q)$ 说的是「模型多差就多付多少」，但符号码受整数码长拖累，兑现不干净；算术编码把这层拖累去掉了 —— 一个自回归语言模型 + 一个算术编码器，就是一个压缩器，压缩率直接读出模型的交叉熵。当代「用 LLM 做无损压缩」（LLMZip / DeepMind 的 *Language Modeling Is Compression*）用的正是这一章的算法，一行没改。
- **编码器与解码器共用同一个模型的「同卵双胞胎」结构**（书页 111、115），就是自回归生成里 teacher forcing 与 KV cache 复用的同一件事：解码端必须能重放编码端见过的全部上下文。
- **§6.3「用算术解码器生成随机样本」**（书页 118）—— 把随机比特喂进解码器就得到服从模型分布的样本，且用掉的随机比特数近乎最优。这是采样与压缩互为逆运算的最干净陈述，也是后来 bits-back coding / ANS / 隐变量模型无损压缩（Bits-Back with ASNs、HiLLoC）的祖先。
- **Lempel–Ziv 的「universal」与它的失效条件**（书页 120）：渐近能压到熵，但「渐近」的时间尺度对多数源长到不可行。这段话可以直接搬去评价任何「无需先验知识的通用方法」。
- 作者在书页 121 顺手放了一句话，值得记下来：一个能发现任意源的概率分布的通用压缩器，就是一个通用人工智能。

## 目标

1. **知识目标**
   - 说清算术编码的三层对象各是什么、怎么互相咬合：**二进制串 ↔ $[0,1)$ 的子区间**（书页 112 图 6.1）、**概率模型 ↔ $[0,1)$ 的子区间**（图 6.2）、以及把两者对齐的编码动作
   - 能写出累积概率 $Q_n$、$R_n$ 的定义（式 6.2、6.3）并手跑 Algorithm 6.3（书页 113）
   - 能复述 Ex 6.1 的结论与证法：**终止一条消息的开销永不超过 2 bit**，相对于 $h(x\mid\mathcal{H})=\log_2\frac1{P(x\mid\mathcal{H})}$。说清这个「2 bit」是**整条消息**的、不是每符号的 —— 这正是它甩开符号码的地方
   - 说清算术编码为什么只需算 $N|\mathcal{A}|$ 个条件概率，而「Huffman + 大分块」要枚举所有块序列（书页 115「The big picture」）
   - 能陈述 Laplace 规则如何嵌进算术编码当预测模型（式 6.7、书页 116-117 的三条建模假设），并说清 Dirichlet 模型里 $\alpha$ 调的是什么（式 6.12）
   - 能手跑基本 Lempel–Ziv 的编码与解码（书页 119-120），说清指针宽度 $\lceil\log_2 s(n)\rceil$ 从哪来
   - 说清 LZ 的「universal」是什么意义上的、以及它在什么条件下不兑现；能说出 LZ 与算术编码的哲学差别与「common ground」（书页 121）
2. **能力目标**
   - 给定模型与源串，能算出区间并写出编码；给定编码，能解码（Ex 6.7）
   - 能把「从 $N$ 个里选 $K$ 个」「按密度 $f$ 生成随机比特串」这类组合/采样问题翻译成算术编码（Ex 6.7、6.8、6.10）
   - 能估计算术编码后文件长度的**均值与标准差**（Ex 6.9、6.17）—— 这是第 4 章典型集那套语言在本章的复用
3. **流程目标**
   - **第 5 步的规则在本轮被改写**：核心算法由人类手敲、AI 不得代笔，除作者标 `C` 的题外代码环节由人类发起。起因、证据与新判据见 `PLAN.md` §4 与 `CLAUDE.md` 的对应小节
   - 第 4、5 章的 §Summary 都被约定为「复述写完再读」。本章的 §6.6 是**三章合一**的总结，同一约定继续适用，但对照面更大（见 `PLAN.md` §2）

## 范围

### 读

**书页 109-123**（PDF 121-135），即 `About Chapter 6` + 章首页 + §6.1-§6.6。

- **§6.6 Summary（书页 122-123）在闭卷复述写完之前不读** —— 它是作者版的 Ch4+Ch5+Ch6 三章复述，先读等于拿到本章（以及前两章）的结构。理由与 round 5、round 6 对 §4.6 / §5.7 的处理相同
- §6.7-§6.8 Exercises（书页 123-127）按题单做；§6.9 Solutions（书页 127-131）只在判卷时按题查阅

切成 **2 个阅读单元**（细节见 `PLAN.md` §2）：

| 单元 | 范围 | 论点 |
| - | - | - |
| **A** | `About Ch6` + 章首页 + §6.1 + §6.2 + §6.3（书页 109-119 上段） | **压缩 = 概率建模 + 一个与模型解耦的编码器**。把整条消息映到 $[0,1)$ 里一个长度等于其概率的子区间，就能把「每符号至少 1 bit」的下限整个绕开，总开销压到 2 bit 以内；这台机器反着转还能当采样器和文字输入法用 |
| **B** | §6.4 + §6.5（书页 119-122） | **另一条哲学：不建模也能压**。LZ 用「指向自己历史的指针」替代概率模型，对任意遍历源渐近达到熵（universal）；但这个渐近的时间尺度常常不可行，实测表现取决于文件里有没有短串重复 |

### 做

**本章 22 道题：8 道老鼠、11 道 ▷、3 道无标记，`C` 题 0 道。**

- **第一档（必做）= 8 道老鼠**：6.1、6.3、6.7、6.14、6.15、6.16、6.17、6.18
- **第二档 = 11 道 ▷**：时间够就做，不做也不欠账（题槽已在 `EXERCISES.md` 里备好）
- 本章**没有**类似 `About Chapter 6` 对第 5 章那种「should have worked on most of the exercises」的外部指示，因此不预先把 ▷ 收进必做（依据见 `PLAN.md` §1）

内嵌在正文里的有 6 道（Ex 6.1-6.6，书页 115-120），其余 16 道集中在 §6.7-§6.8。

### 实现

**本章 `C` 题为 0**，因此本轮**不预排任何实现**，等人类发起（依据是本轮改写的 `CLAUDE.md` 第 5 步规则：核心算法由人类手敲、AI 不得代笔，除 `C` 题外代码环节由人类发起）。

若日后发起，书上直接印出了可当测试期望值用的具体串——§6.2 把 `bbba␣` 编成 `100111101`（书页 114-115），Ex 6.5 / 6.6 给了 LZ 的编解码答案（书页 128），§6.5 给了实测压缩表。备料清单见 `PLAN.md` §4。

## 约束

- **铁律照旧**：每一轮交互人类先输出，AI 才能输出。第 0 步只给地图与问题，不讲内容；`RESTATE.md` 100% 人类手写。
- **§6.6 Summary 不算在裸读范围内。** 读完 §6.5 就合上，写完自己的复述再回去对。
- 引用原书必须给页码，不得凭记忆复述 MacKay 的解法。**本章 22 道题里有 13 道没有作者解答**（见 `PLAN.md` §7），这些题的判卷是 AI 的独立推导，会在 `EXERCISES.md` 里逐题标出。
- 文档一律中文，公式用 MathJax LaTeX，中英文之间加空格。

## 待确认项（开轮 2026-09-05 已全部拍板）

1. **阅读单元切分** → 取 `PLAN.md` §2 的方案：2 个单元，A = §6.1-§6.3、B = §6.4-§6.5，§6.6 留作复述后的对照物
2. **第 5 步实现** → **本轮不预排，等人类发起**。同时把 `CLAUDE.md` 第 5 步的规则由「人类主导 + AI 全速」改成「人类手敲 + AI 打辅助」，详见 `PLAN.md` §4
