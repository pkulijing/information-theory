# PLAN · 第 1 章 Introduction to Information Theory

对应需求见 [PROMPT.md](PROMPT.md)。本轮走**精读档**完整六步。

## 0. 本章的物理版图（读之前先把地形摸清）

由 `itila.corpus.query` 从 `book.pdf` 实测得出，不凭记忆。**换算关系 PDF 页 = 书页 + 12**（PDF 15 底部印的书页是 3）：

| 节 | 标题 | 书页 | PDF 页 |
| - | - | - | - |
| 1.1 | How can we achieve perfect communication over an imperfect, noisy communication channel? | 3-5 | 15-17 |
| 1.2 | Error-correcting codes for the binary symmetric channel | 5-14 | 17-26 |
| └ | Repetition codes | 5-8 | 17-20 |
| └ | Block codes – the (7, 4) Hamming code | 8-10 | 20-22 |
| └ | Syndrome decoding for the Hamming code | 10-11 | 22-23 |
| └ | General view of decoding for linear codes: syndrome decoding | 11-12 | 23-24 |
| └ | Summary of codes' performances | 13 | 25 |
| 1.3 | What performance can the best codes achieve? | 14-15 | 26-27 |
| └ | Shannon's noisy-channel coding theorem | 15 | 27 |
| 1.4 | Summary | 15-16 | 27-28 |
| 1.5 | Further exercises | 16 | 28 |
| 1.6 | Solutions | 16-21 | 28-33 |

> `query chapter 1` 报的章起始页为「书页 4」，比实际大 1（章首页实为书页 3）—— 是 `corpus` 的章起始页判定问题，习题页码不受影响（已逐条核对）。留待日后单独开轮修，不在本轮范围。

习题（共 11 道，其中「老鼠」必做 8 道、`C` 标记 0 道）：

| 题号 | 难度 | 推荐度 | 书页 | 解答 |
| - | - | - | - | - |
| Ex 1.2 | [2] | 🐭 必做 | 7 | p.16 |
| Ex 1.3 | [3] | 🐭 必做 | 8 | p.16 |
| Ex 1.4 | [1] | ▷ | 12 | — |
| Ex 1.5 | [1] | 🐭 必做 | 13 | — |
| Ex 1.6 | [2] | 🐭 必做 | 13 | p.17 |
| Ex 1.7 | [2] | 🐭 必做 | 13 | p.19 |
| Ex 1.8 | [2] | ▷ | 13 | — |
| Ex 1.9 | [4] | 🐭 必做 | 14 | p.19 |
| Ex 1.10 | [3] | 🐭 必做 | 14 | p.20 |
| Ex 1.11 | [4] | 🐭 必做 | 14 | p.21 |
| Ex 1.12 | [2] | ▷ | 16 | p.21 |

## 1. 阅读单元切分

CLAUDE.md 要求「粒度要细，每一节走一遍」。第 1 章切成 **4 个单元**，每个单元独立走一遍 0→1→2→3，做题按单元穿插：

| 单元 | 覆盖 | 书页 | PDF 页 | 单元后做的题 |
| - | - | - | - | - |
| **A** | 1.1 全节 | 3-5 | 15-17 | — |
| **B** | 1.2 Repetition codes | 5-8 | 17-20 | Ex 1.2、1.3 |
| **C** | 1.2 Hamming code + syndrome decoding + 性能小结 | 8-13 | 20-25 | Ex 1.4-1.8 |
| **D** | 1.3 + 1.4 | 14-16 | 26-28 | Ex 1.9、1.10、1.11 |

**Ex 1.9-1.11 刻意压到单元 D 之后**：这三道是「你自己设计一个码」的开放题，题干本身写着「做不出来才是重点」。先自己撞一遍南墙，再读 1.3 节 Shannon 的翻盘结论，才有被证伪的学习信号；顺序反了就成了「知道答案后做题」。

四个单元共用一份 `RESTATE.md` / `INTERROGATION.md` / `PREVIEW.md`，内部按单元分节追加，不拆成四个文件。

### 进度断点（换机器接续时先看这里）

> **每完成一格就地更新，这是本轮唯一的「我在哪」真源。** 对话记录不跨机器，进度不落盘就得从头翻文件推断。

| 单元 | 0 预览 | 1 裸读 | 2 复述 | 3 拷问 | 4 做题 |
| - | - | - | - | - | - |
| **A** | ✅ | ✅ | ✅ | ✅ | — |
| **B** | ✅ | ✅ | ✅ | ✅ | ✅ Ex 1.2、1.3 |
| **C** | ✅ | ✅ | ✅ | ✅ | ✅ Ex 1.4-1.8 |
| **D** | ✅ | ✅ | ✅ | ✅ | ✅ Ex 1.10-1.12（1.9 主动跳过） |

**本轮已完成，无下一个动作。** 全章四单元六步走完，收尾见 [`SUMMARY.md`](SUMMARY.md)。

**单元 D 做题范围的两次调整**（`PREVIEW.md` 单元 D 已详述其一）：

1. 本表原列 Ex 1.9-1.11，实际加入 1.5 节的 **Ex 1.12**；1.9 / 1.11 为 `[4]` 开放设计题，按「量力」处理，1.10 与 1.12 为重点。
2. **Ex 1.9 主动跳过，不算遗漏。** 它是「自己设计一个码并估计其错误概率、加进图 1.18」的开放题（书页 14，`[4]`），题干自陈 "Don't worry if you find it difficult... that's the point of this exercise"。其学习价值（撞一次南墙，体会造码之难）已由 Ex 1.11 完整兑现 —— 1.11 是同类开放设计题，且在判卷里得到了正面处理。**重复撞同一堵墙的边际收益低于成本，故跳过。**
3. **Ex 1.11 作答但未答对**：交的是界的推导而非一个码，判卷已指出并给了第 1 级提示，留作后续可选补做（见 `SUMMARY.md` 后续 TODO）。

**第 5 步「实现」本章为空**：`uv run python -m itila.corpus.query code 1` 返回 0 题 —— MacKay 在第 1 章没有标记任何 `C`（需计算机）习题。这不是跳过，是本章确实没有该类题源。判卷过程中的数值验算（穷举 $2^9$ 噪声图样、Ramanujan–Nagell 解搜索等）为一次性核对脚本，未沉淀进 `src/itila/`。

**换机器后的环境准备**（`book.pdf` 与 `book/` 均 gitignore，不随 git 走）：

```bash
git clone <repo> && cd information-theory && git checkout round1
# 按 README「教材获取」下载 book.pdf 放仓库根
uv sync && uv run python -m itila.corpus.build   # 重建检索产物，约 10 秒
```

第 5、6 步是全章读完后的收尾，不按单元推进，故不入本表。

## 2. 六步的落地约定

| 步 | 主体 | 本轮怎么做 | 产物 |
| - | - | - | - |
| 0 预览 | AI | 每个单元开读前，AI 给「地图 + 3 个预测靶子」。**只给要解决什么问题、引入哪几个新对象的名字，不解释这些对象是什么**。给出的同时逐字落盘 | `PREVIEW.md` |
| 1 裸读 | 人类 | 啃 `book.pdf` 原文。允许问的局部问题清单见 CLAUDE.md | — |
| 2 闭卷复述 | 人类 | 合上书手写 | `RESTATE.md` |
| 3 拷问 | AI | 逐条对照原文，按「遗漏 / 错误 / 术语正确性幻觉」三类分。**每条必须带书页页码作为证据** | `INTERROGATION.md` |
| 4 做题 | 人类 | 8 道必做题，卡满 20 分钟才准分级求助（提示 → 起手式 → 完整解答，不许跳级） | `EXERCISES.md` |
| 5 实现 | 人类主导 + AI 全速 | 见下节 | `src/itila/coding/` + `tests/coding/` |
| 6 复习 | AI | 拿第 3、4 步的实际错误隔期重考 | 追加根目录 `MISTAKES.md` |

**关于 `RESTATE.md` 的创建方式（本轮定的规矩，日后各章沿用）**：AI **只创建一个空文件 + 一行「本文件由人类手写」的说明**，**不预置任何小标题**。理由：小标题本身就是复述该考的东西 —— 给出「1.1 讲了什么 / 1.2 讲了什么」的空槽位，等于把本章的结构白送给人类，而「能不能自己组织出结构」正是闭卷复述最有价值的那部分信号。

## 3. 第 5 步实现方案

本章 `C` 标记题为 0 道，所以实现目标由本轮自拟。选定的抓手是：**把第 1 章的手算习题变成可执行的验算**。

### 3.1 落点与命名

新建 `src/itila/coding/`（按主题分包，不按章号分包 —— 第 5 章 Symbol Codes、第 6 章 Stream Codes 将来都进得来）：

```
src/itila/coding/
├── __init__.py
├── binary_symmetric_channel.py   # class BinarySymmetricChannel
├── repetition_code.py            # class RepetitionCode      (R_N，本章用 R_3)
└── hamming_code.py               # class HammingCode74
tests/coding/
├── test_binary_symmetric_channel.py
├── test_repetition_code.py
└── test_hamming_code.py
```

三条约定：

- **保持零运行时依赖**（`dependencies = []`，与 round 0 一致）。不引 numpy：GF(2) 上的 $\mathbf{H}\mathbf{n}=\mathbf{z}$ 手写出来只有几行，而 numpy 会把这层线性代数藏进 `@` 里 —— 学习目的下，藏起来的正是要练的东西。
- 命名贴书：`syndrome`、`parity_check_matrix`、`block_error_probability` 对应书里的 $\mathbf{z}$、$\mathbf{H}$、$p_B$，便于回查原文。
- 遵循 `playbooks/python.md` §3.1：三个概念各成一类，不铺 free function。

### 3.2 API 草案

```python
class BinarySymmetricChannel:
    def __init__(self, f: float, seed: int | None = None) -> None: ...
    def transmit(self, bits: Sequence[int]) -> list[int]: ...   # 逐位以概率 f 翻转

class RepetitionCode:
    def __init__(self, n: int) -> None: ...        # R_n，本章 n = 3
    rate: float                                     # R = 1/n
    def encode(self, source: Sequence[int]) -> list[int]: ...
    def decode(self, received: Sequence[int]) -> list[int]: ...   # 多数表决

class HammingCode74:
    rate: float                                     # R = 4/7
    generator_matrix: tuple[tuple[int, ...], ...]        # G^T，式 (1.26)/(1.29)
    parity_check_matrix: tuple[tuple[int, ...], ...]     # H，式 (1.30)
    def encode(self, source: Sequence[int]) -> list[int]: ...        # t = G^T s
    def syndrome(self, received: Sequence[int]) -> tuple[int, int, int]: ...  # z = H r
    def decode(self, received: Sequence[int]) -> list[int]: ...      # 校验子译码
```

外加一个跑蒙特卡洛的函数 / 类方法，估计给定 $f$ 下的 $p_B$ 与 $p_b$，用固定 seed 保证可复现。

### 3.3 TDD 用例清单（先红后绿）

按宪法「测试先行」：下列每条都能在动手前写成「输入 X → 输出 Y」，故**全部先写测试**。

| # | 用例 | 期望值来源 |
| - | - | - |
| T1 | `HammingCode74` 编码后前 4 位等于源比特（式 1.29 的 $\mathbf{G}^{\mathsf T}=[\mathbf{I}_4;\mathbf{P}]$ 结构） | 书页 12，式 (1.29) |
| T2 | $\mathbf{H}\mathbf{G}^{\mathsf T}=\mathbf{0}$（3×4 全零） | **Ex 1.4 的人类解答** |
| T3 | 全部 16 个码字的校验子皆为 $(0,0,0)$，式 (1.31) | 书页 12 |
| T4 | Ex 1.5 的四个接收串 (a)-(d) 译码结果 | **Ex 1.5 的人类解答** |
| T5 | 任意单比特错误都能被纠正（穷举 16 码字 × 7 位 = 112 例） | 书页 12「Summary of the (7,4) Hamming code's properties」 |
| T6 | 零校验子噪声向量的个数 | **Ex 1.7 的人类解答** |
| T7 | 蒙特卡洛估计的 $p_B$ 与 $21f^2$ 在小 $f$（如 $f=10^{-2}$）下同阶 | 题干 Ex 1.6(a) 已给出系数 21 |
| T8 | `RepetitionCode(3)` 的多数表决译码 + 蒙特卡洛 $p_b$ 与 Ex 1.2 的解析式吻合 | **Ex 1.2 的人类解答** |
| T9 | `BinarySymmetricChannel(f=0)` 恒等透传；`f=1` 全翻转；固定 seed 结果可复现 | 定义 |

**T2 / T4 / T6 / T8 的期望值必须等人类做完对应习题后才填**，顺序不可颠倒 —— AI 提前从 1.6 节解答页（书页 17-21）抄进测试，等于替人类做了第 4 步，本仓库铁律不允许。因此第 5 步排在第 4 步之后，不并行。

代码与人类答案不一致时的处理：**先当成人类算错**（更常见），查不出再怀疑实现；两边都自认没错时才翻解答页，且结论写进 `MISTAKES.md`。

### 3.4 实现范围（待确认项 1）

| 档 | 内容 | 代价 |
| - | - | - |
| **A（推荐）** | 上述 3.1-3.3 全部：BSC + $R_3$ + Hamming(7,4) + 蒙特卡洛 $p_B/p_b$，9 条用例 | 中 |
| B | 只做 `HammingCode74`（编码 / 校验子 / 译码），砍掉 BSC 与蒙特卡洛 | 小 |
| C | A + 复现书页 14 图 1.18 的 $(R, p_b)$ 散点图（含 BCH 家族对比） | 大：BCH 码需另查参数表，超出本章范围 |

**推荐 A**：$p_B$ 与 $p_b$ 的区别（式 1.33 / 1.34）是本章最容易「术语用对、理解全错」的点之一，而蒙特卡洛正是把这个区别逼出来的手段 —— 砍掉它（选 B）等于放过本章最该练的地方。C 的增量收益是一张图，代价却要引入本章没讲的 BCH 码。

## 4. 交付物与提交规划

| # | 交付物 | 阶段 |
| - | - | - |
| 1 | `docs/1-第1章-信息论导引/PROMPT.md` + `PLAN.md` | 计划（本次提交） |
| 2 | `RESTATE.md`（人类手写，四个单元分节） | 步 2 |
| 3 | `INTERROGATION.md`（AI 拷问，带页码证据） | 步 3 |
| 4 | `EXERCISES.md`（8 道必做题的人类解答 + AI 判卷） | 步 4 |
| 5 | `src/itila/coding/` + `tests/coding/` | 步 5 |
| 6 | `MISTAKES.md` 追加第 1 章条目 | 步 6 |
| 7 | `SUMMARY.md` + `DEVTREE.md` 更新 | `/finish` |

commit 切分（每次 commit 前自动走 `/review-loop`）：

1. `docs: 第 1 章学习计划` —— PROMPT + PLAN
2. `docs: 第 1 章闭卷复述与拷问` —— RESTATE + INTERROGATION
3. `docs: 第 1 章必做题解答` —— EXERCISES
4. `feat(coding): 实现 (7,4) 汉明码与二元对称信道` —— src + tests
5. `docs: 第 1 章总结` —— SUMMARY + MISTAKES + DEVTREE（由 `/finish` 收口）

## 5. DEVTREE Epic 归属（待确认项 2）

`DEVTREE.md` 现有叶 Epic 中，「第一部分 数据压缩」下的三个（概率与熵基础 / 信源编码与符号码 / 流式编码）**没有一个贴合第 1 章** —— 第 1 章讲的是纠错码与噪声信道，是全书的问题引子，压根不属于数据压缩。

提议：在 ROOT 下新增一个 Epic **「导引」**，含单个叶 Epic **「问题意识与纠错码初探」**，本轮（round 1）挂进去。

按 `DEVTREE.md` 的约定，Epic 结构由作者主导维护，AI 只提议、**等确认后才写入**。此项不阻塞开读，可在 `/finish` 时一并落定。

## 6. 风险与已知边界

- **AI 剧透风险**：本轮 AI 已因写 PLAN 而读过第 1 章原文（含部分习题题干）。防线是流程本身 —— 第 0 步只给对象名与问题、不给内容；第 3 步在人类交出 `RESTATE.md` 之后才开口。人类若发现 AI 越界抢答，直接打断即可。
- **同模型自审的盲区**：第 3 步拷问由 Claude 做，与写 PLAN 的是同一模型家族，对「人类和 AI 同时误解某处」的情形无免疫力。缓解手段只有一个：拷问必须给页码，人类可逐条回原文核。
- **worktree 环境**：本轮 worktree 已实测准备完毕 —— 软链 `book.pdf`（`.gitignore` 中该条无尾斜杠，软链同样被忽略，`git status` 干净）、`uv sync` + `uv run python -m itila.corpus.build` 通过。`book/` 是 worktree 内本地重建的真目录，不是软链。
