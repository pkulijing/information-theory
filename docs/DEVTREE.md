# 开发树

## 分类图例

| 图标 | 类型 | 说明 |
| - | - | - |
| 🌱 | 初建 | 某功能域首次从零建立 |
| ✨ | 功能 | 扩展用户可感知的能力 |
| 🐛 | 修复 | 纠正缺陷或回归 |
| 🏗️ | 重构 | 内部结构改善，用户行为不变 |
| 📦 | 工程 | 打包/CI/分发/工具链 |
| 🔬 | 探索 | 调研，可能被搁置 |

## 可视化

```mermaid
%%{init: {'flowchart': {'rankSpacing': 30, 'nodeSpacing': 20}}}%%
graph TD
  classDef genesis  fill:#d4edda,stroke:#28a745,color:#155724,font-weight:bold
  classDef feature  fill:#cce5ff,stroke:#0d6efd,color:#003d8f,font-weight:bold
  classDef bugfix   fill:#f8d7da,stroke:#dc3545,color:#721c24,font-weight:bold
  classDef refactor fill:#fff3cd,stroke:#ffc107,color:#664d03,font-weight:bold
  classDef infra    fill:#e2d9f3,stroke:#6f42c1,color:#3d1a78,font-weight:bold
  classDef research fill:#e2e3e5,stroke:#6c757d,color:#383d41,font-weight:bold
  classDef epic     fill:#f8f9fa,stroke:#adb5bd,color:#495057,font-weight:bold,font-size:15px

  ROOT["information-theory"]:::epic
  ROOT --> infra["工程基建"]:::epic
  ROOT --> intro["导引"]:::epic
  ROOT --> p1["第一部分 数据压缩"]:::epic
  ROOT --> ch["依赖变量与信道"]:::epic
  ROOT --> gr["图上的推断"]:::epic
  ROOT --> p4["第四部分 概率与推断"]:::epic
  ROOT --> p5["第五部分 神经网络"]:::epic
  infra --> infra1
  intro --> intro1
  p1 --> p1a
  p1 --> p1b
  p1 --> p1c
  ch --> ch1
  gr --> gr1
  p4 --> p4a
  p4 --> p4b
  p4 --> p4c
  p4 --> p4d
  p4 --> p4e
  p5 --> p5a
  p5 --> p5b

  subgraph infra1["🔄 工具链与仓库骨架"]
    direction TB
    N0["📦 0 · 教材检索工具链"]:::infra
    N3["📦 3 · 学习记录合并视图"]:::infra
    N0 ~~~ N3
  end

  subgraph intro1["🔄 导引与问题意识"]
    direction TB
    N1["🌱 1 · 第 1 章 信息论导引"]:::genesis
  end

  subgraph p1a["🔄 概率与熵基础"]
    direction TB
    N2["🌱 2 · 第 2 章 概率熵与推断"]:::genesis
    N4["✨ 4 · 第 3 章 推断进阶"]:::feature
    N2 ~~~ N4
  end

  subgraph p1b["🔄 信源编码与符号码"]
    direction TB
    N5["🌱 5 · 第 4 章 信源编码定理"]:::genesis
    N6["✨ 6 · 第 5 章 符号码"]:::feature
    N5 ~~~ N6
  end

  subgraph p1c["🔄 流式编码"]
    direction TB
  end

  subgraph ch1["🔄 依赖变量与互信息"]
    direction TB
  end

  subgraph gr1["🔄 消息传递"]
    direction TB
  end

  subgraph p4a["🔄 聚类与最大似然"]
    direction TB
  end

  subgraph p4b["🔄 精确推断与模型比较"]
    direction TB
  end

  subgraph p4c["🔄 蒙特卡洛方法"]
    direction TB
  end

  subgraph p4d["🔄 变分法"]
    direction TB
  end

  subgraph p4e["🔄 决策论与贝叶斯观点"]
    direction TB
  end

  subgraph p5a["🔄 学习即推断"]
    direction TB
  end

  subgraph p5b["🔄 高斯过程"]
    direction TB
  end
```

## 节点索引

> 最后更新：2026-09-05 | 共 7 轮

| # | 名称 | 类型 | 所属 Epic | 一句话描述 |
| - | - | - | - | - |
| 0 | 教材检索工具链 | 📦 工程 | 工具链与仓库骨架 | 把 book.pdf 切成按章可检索的文本，建立页码映射与 418 道习题的结构化索引 |
| 1 | 第 1 章 信息论导引 | 🌱 初建 | 导引与问题意识 | 四单元走完六步精读第 1 章，产出复述 / 拷问 / 11 道习题判卷与 12 条错题，并从实践里长出三条读书流程规则 |
| 2 | 第 2 章 概率熵与推断 | 🌱 初建 | 概率与熵基础 | 三单元走完 0-4 步精读第 2 章，产出 22 道习题判卷与 9 条错题；把熵线与推断线两条主线都落成可执行代码，266 条测试的期望值只来自书上印出的数与人类手算的结果 |
| 3 | 学习记录合并视图 | 📦 工程 | 工具链与仓库骨架 | 把一章的四份记录编织成单页 HTML 并排看，公式在生成时转 MathML；否掉「合并源文件」与「改用 Jupyter」两案，保住 RESTATE 的所有权边界 |
| 4 | 第 3 章 推断进阶 | ✨ 功能 | 概率与熵基础 | 两单元走完 0-4 步精读第 3 章，11 道习题全判；抓到一条贯穿四题的错误——条件取在「从数据概括出来的一句话」上；本章 0 道 `C` 题，第 5 步有理由地不做 |
| 5 | 第 4 章 信源编码定理 | 🌱 初建 | 信源编码与符号码 | 两单元走完 0-4 步精读第 4 章，§4.5 按作者指示绕道；12 道题全判，抓到一条贯穿全章的错误——三值工具被当二值用；单元 A 拷问三栏全空，长出「一条发现若要靠对方选错读法才成立就不报」这条判据 |
| 6 | 第 5 章 符号码 | ✨ 功能 | 信源编码与符号码 | 两单元走完 0-4 步精读第 5 章，16 道题全判；主线错误是 Kraft 定理的两句话被压成一句（5.19 判错、5.25 跳步）；5.33 第二问「不完备⇒次优」课本三处只断言不证明，判卷补出靠码长整数性的完整证明；第 5 步实现由方案 B 改判为不做 |

## 章节分档

**本区块是各章档位的单一真源**，由作者维护。三档定义见 [CLAUDE.md](../CLAUDE.md#章节分档)：精读档 0-4 步走全（第 5 步实现除作者标 `C` 的题外由人类发起、第 6 步复习由人类按需发起，两者都不是精读档的固定收尾）、通读档只走 0-1-2 步、索引档不读原文只留一页存档。

**不确定的章一律先进通读档，读完当场决定升不升精读** —— 改一个字即可，不要为此纠结。

章节标题已于 round 0 与 `book.pdf` 目录（p.vi）逐条核对。

### MacKay 本人的两条路线

序言 p.vii-x 给了四张课程路线图（灰底为收录）。其中两张与本仓库目标相关，「收录」列即取自它们：

- **剑桥课** = MacKay 在剑桥开的旗舰课 "Information Theory, Pattern Recognition, and Neural Networks"，与本仓库目标最贴
- **ML 课** = "A Course on Bayesian Inference and Machine Learning"，纯机器学习向，跳过全部数据压缩与信道编码

**两门课都不收的章，本仓库一律不进精读档** —— 这是把「我觉得重要」换成外部证据的一道闸。反过来两门都收的章，降档要给出理由。

序言另有两条一手指示，直接写进各章 `PLAN.md`：

- Ch 4 与 Ch 10 是全书两个硬核定理章，**初读者应在 4.5 节与 10.4 节掉头**，后面是进阶内容
- Part III 初读时全部可选，**唯一例外是 Ch 16 (Message Passing)**（独立印证了把 Ch 16 补回精读档的判断）

### 精读档（20 章）

| 章 | 标题 | 收录 | 为什么精读 |
| - | - | - | - |
| 1 | Introduction to Information Theory | 剑桥 | 汉明码引入，全书的问题意识 |
| 2 | Probability, Entropy, and Inference | 剑桥 + ML | 全书基石：熵、Jensen、贝叶斯 |
| 3 | More about Inference | 剑桥 + ML | 贝叶斯推断第一次实战 |
| 4 | The Source Coding Theorem | 剑桥 | 典型集。**初读在 4.5 节掉头** |
| 5 | Symbol Codes | 剑桥 | Kraft 不等式、Huffman |
| 6 | Stream Codes | 剑桥 | 算术编码，实现价值高 |
| 8 | Dependent Random Variables | 剑桥 | **互信息** —— InfoNCE / 信息瓶颈 / 解耦度量的共同基础 |
| 16 | Message Passing | 剑桥 + ML | belief propagation 源头；序言点名 Part III 唯一必读 |
| 20 | An Example Inference Task: Clustering | 剑桥 + ML | 推断任务的具体化 |
| 21 | Exact Inference by Complete Enumeration | 剑桥 + ML | 精确推断的基线 |
| 22 | Maximum Likelihood and Clustering | 剑桥 + ML | EM 算法 |
| 24 | Exact Marginalization | 剑桥 + ML | 边缘化是贝叶斯的核心动作 |
| 27 | Laplace's Method | 剑桥 + ML | 近似推断的第一把刀 |
| 28 | Model Comparison and Occam's Razor | ML | 证据与自动奥卡姆，全书思想高点之一 |
| 29 | Monte Carlo Methods | 剑桥 + ML | 重要性采样、Metropolis、Gibbs |
| 30 | Efficient Monte Carlo Methods | 剑桥 + ML | HMC、slice sampling、overrelaxation |
| 33 | Variational Methods | 剑桥 + ML | **直通 VAE 的 ELBO** |
| 41 | Learning as Inference | 剑桥 + ML | 「训练即推断」视角，理解正则化 / 贝叶斯深度学习的正门 |
| 44 | Supervised Learning in Multilayer Networks | 剑桥 + ML | ⬆️ 由通读升精读：Ch41 视角在多层网络上的落地，两门课都收 |
| 45 | Gaussian Processes | 剑桥 + ML | GP 在当代 AI 仍活跃 |

### 通读档（18 章）

| 章 | 标题 | 收录 | 备注 |
| - | - | - | - |
| 7 | Codes for Integers | 都不收 | 短，扫一遍 |
| 9 | Communication over a Noisy Channel | 剑桥 | 信道容量的概念值得知道 |
| 10 | The Noisy-Channel Coding Theorem | 剑桥 | 全书智力高峰，**读但不做题**，且**在 10.4 节掉头** |
| 23 | Useful Probability Distributions | 都不收 | ⬇️ 由精读降通读：工具箱 / 查阅章，用到再回来翻 |
| 25 | Exact Marginalization in Trellises | 都不收 | 通信味重 |
| 26 | Exact Marginalization in Graphs | 都不收 | ⬇️ 由精读降通读：两门课都不收，图模型主线交给 Ch 16 |
| 31 | Ising Models | ML | 与 Ch 43 玻尔兹曼机呼应 |
| 32 | Exact Monte Carlo Sampling | 剑桥 + ML | coupling from the past |
| 34 | Independent Component Analysis | ML | 潜变量建模 |
| 35 | Random Inference Topics | 都不收 | 杂项 |
| 36 | Decision Theory | 都不收 | ⬇️ 由精读降通读 |
| 37 | Bayesian Inference and Sampling Theory | 都不收 | ⬇️ 由精读降通读：方法论/哲学向，读完 Part IV 再回看更有味道 |
| 38 | Introduction to Neural Networks | 剑桥 + ML | 两门课都收，别跳 |
| 39 | The Single Neuron as a Classifier | 剑桥 + ML | 逻辑回归的信息论讲法 |
| 40 | Capacity of a Single Neuron | 剑桥 + ML | 与 Ch 8 的容量概念呼应 |
| 42 | Hopfield Networks | 剑桥 + ML | 历史价值高，实现有趣 |
| 43 | Boltzmann Machines | ML | 同上 |
| 47 | Low-Density Parity-Check Codes | 剑桥 + ML | ⬆️ 由索引升通读：Ch 16 消息传递的落点，两门课都收（注：LDPC 是 MacKay 本人的研究领域，存在偏好） |

### 索引档（12 章）

Ch 11（Error-Correcting Codes and Real Channels，剑桥课收但通信工程向）、Ch 12-15（Hash Codes / Binary Codes / Very Good Linear Codes Exist / Further Exercises）、Ch 17-19（Constrained Noiseless Channels / Crosswords and Codebreaking / Why have Sex?）、Ch 46（Deconvolution）、Ch 48-50（Convolutional and Turbo Codes / Repeat-Accumulate Codes / Digital Fountain Codes）。

各章只在真正需要时补一页存档：这章讲什么、将来什么情况下要回来读。

## Epic 结构

（此区块由作者主导维护；AI 仅在有新开发项且作者尚未自行加入时，提议追加并等确认后写入。叶 Epic 带「状态」与「轮次」字段，非叶 Epic 仅作分组。）

### 工程基建

#### 工具链与仓库骨架

- 状态：进行中
- 轮次：0, 3

### 导引

#### 导引与问题意识

- 状态：进行中
- 轮次：1

### 第一部分 数据压缩

#### 概率与熵基础

- 状态：进行中
- 轮次：2, 4

#### 信源编码与符号码

- 状态：进行中
- 轮次：5, 6

#### 流式编码

- 状态：进行中
- 轮次：

### 依赖变量与信道

#### 依赖变量与互信息

- 状态：进行中
- 轮次：

### 图上的推断

#### 消息传递

- 状态：进行中
- 轮次：

### 第四部分 概率与推断

#### 聚类与最大似然

- 状态：进行中
- 轮次：

#### 精确推断与模型比较

- 状态：进行中
- 轮次：

#### 蒙特卡洛方法

- 状态：进行中
- 轮次：

#### 变分法

- 状态：进行中
- 轮次：

#### 决策论与贝叶斯观点

- 状态：进行中
- 轮次：

### 第五部分 神经网络

#### 学习即推断

- 状态：进行中
- 轮次：

#### 高斯过程

- 状态：进行中
- 轮次：
