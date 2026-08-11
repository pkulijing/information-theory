# PLAN —— 教材检索工具链

## 1. 实证结论（先于设计，全部可复现）

按 `/start`「外部行为断言先实证」，动手前把 issue 里三条关于 PDF 行为的断言逐一跑过。**结论推翻了 issue 中的方向 A。**

复现前提：`book.pdf` 在仓库根（worktree 内为软链），poppler 26.08.0。

| # | 断言 | 实测结果 | 复现命令 |
| - | - | - | - |
| 1 | 习题行可从文本层解析 | ✅ 成立。全书 **418** 道 `Exercise N.M` | `pdftotext -layout book.pdf - \| grep -cE '^\s*(\. )?Exercise [0-9]+\.[0-9]+'` |
| 2 | 难度与解答页可解析 | ✅ 基本成立。合并写在一个上标括号里：`[2 ]`（无解答）/ `[2, p.17]`（有解答）。计 258 + 144 = **402 / 418**，**约 4% 因上标定位被 `-layout` 打乱而丢失** | `pdftotext -layout book.pdf - \| grep -oE '\[[1-5] \]\|\[[1-5], ?p\.[0-9]+\]' \| wc -l` |
| 3 | ▷（Recommended）可解析 | ✅ 成立。▷ 在文本层降级为一个**行首孤立点**，计 **208** 条 | 见下方「▷ 判定」 |
| 4 | 老鼠（Especially recommended）可解析 | ❌ **不成立**。老鼠是矢量绘制，`pdftotext` 与 `pdfimages` 均无痕 | `pdfimages -list -f 25 -l 25 book.pdf` 只列出一个 1×1 stencil |
| 5 | `C`（需计算机）可解析 | ❌ **不成立**。p.100-260 左边距（`x<64`）只有 73 个 `.`，零个 `C` | `pdftotext -f 100 -l 260 -bbox book.pdf -` 后按 `xMin<64` 过滤 |

**证据锚点（p.25 = 书页 13）**：渲染图上 Exercise 1.5 / 1.6 / 1.7 左边距各有一只老鼠、Exercise 1.8 是 ▷；文本层里恰好只有 1.8 带行首点。这一页同时含两种标记，是最好的回归锚点。

**原断言「方向 A 简单够用」实测不成立** → 改用「文本层 + 版面坐标 + 像素探测」混合方案（原 issue 的方向 B 的轻量版）。

### 关键可用信号

- **`Exercise` 词的 x 恒为 65.02**，▷ 是同一 y 上 `xMin≈56.3` 的独立 `.` 词 → **▷ 可纯靠 bbox 判定，不需要像素**
- **跑页眉可解析出章号与书页码**：verso 形如 `12    1 — Introduction to Information Theory`，recto 形如 `1.2: Error-correcting codes ...    13`。513 / 641 页有页眉，**50 章全部命中**，缺页眉的是章首页 / Part 分隔页 / 前后页（正常版式）
- **PDF 页码 = 书页码 + 12** 恒定（正文部分）。仍按页眉实测推导而非硬编码，并断言一致性

## 2. 设计

### 2.1 模块划分（关键约束：可测性）

`book.pdf` 不在 git 里，CI 与他人 clone 后都没有。因此**所有解析逻辑必须是纯函数、以字符串 / 字节注入**，只在一个薄边界上碰外部进程。

```
src/itila/corpus/
├── poppler.py     # 唯一碰子进程的地方：调 pdftotext / pdftoppm，返回 str / bytes
├── pgm.py         # 极简 P5 PGM 解析 + 矩形墨密度，标准库实现（不引入 pillow）
├── pages.py       # 页切分（\f）、跑页眉解析 → (PDF页, 书页, 章号)
├── chapters.py    # 章 → 连续页码区间
├── exercises.py   # 习题行解析 → 题号 / 难度 / 解答页
├── markers.py     # 推荐等级判定（▷ 靠 bbox；边距墨迹靠 PGM）
├── build.py       # 编排，产出 book/ 下的派生文件
└── query.py       # 读取产物的查询 API（后续每一轮用它）
```

**为什么这样切**：`poppler.py` 之外的每个模块都只吃数据、不吃环境，于是单测可以用极小的合成 fixture 覆盖全部分支，不依赖 `book.pdf`、不依赖本机装没装 poppler。这直接对应 Constitution「环境是被测行为的输入，不是测试环境的属性」。

### 2.2 产物（全部落 `book/`，已 gitignore）

- `book/pages/<PDF页号>.txt` —— 逐页文本
- `book/chapters.json` —— `[{chapter, title, pdf_start, pdf_end, book_start, book_end}]`
- `book/exercises.json` —— `[{chapter, number, difficulty, solution_page, recommend, needs_computer, pdf_page, book_page}]`

`recommend` 取值 `especially` / `recommended` / `none`。

### 2.3 三类标记的判定链

对每道题的 `Exercise` 词坐标 `(65.02, y)`：

1. 同 y（±2pt 容差）上存在 `xMin ∈ [50, 62]` 的 `.` 词 → `recommended`（▷）
2. 否则渲染该页为灰度 PGM，取左边距带 `x ∈ [38, 64]pt`、`y ± 行高` 的矩形，算墨密度：
   - 无墨 → `none`
   - 有墨 → 老鼠或 `C`，按 **2.4** 二分

### 2.4 老鼠 vs `C` —— 计划阶段的风险，**已在实现中消解**

> **实证更正（实现阶段）**：`C` 标记**不在左边距**，而写在难度括号内部
> （`[3C ]` / `[3C, p.46]`）。计划阶段只在边距搜索，因而误判它「无痕」。
> 于是**不需要任何形状二分** —— `C` 从文本层直接可得，边距墨迹只对应老鼠一种。
> 原定的高度阈值方案与 `marker_ambiguous` 退路均**未使用**。

实际判定链因此简化为：

1. 文本层有行首孤立点 → `recommended`（▷）
2. 否则渲染该页，量左边距带的墨密度：≥ 阈值 → `especially`（老鼠），否则 `none`

阈值经全书 79 道题实测校准（150 DPI）：无标记恰为 **0.0000**（18 例）、
▷ 稳定在 **0.0087-0.0089**（40 例）、老鼠 **0.0250-0.0308**（21 例），
三类之间**没有任何交叠样本**，取 **0.015**。这些实测值已写成回归用例
（`tests/corpus/test_markers.py::TestCalibration`）。

### 2.5 不做

- 不解析公式（文本层里 LaTeX 公式区是乱的，本轮不碰；需要公式时回渲染图）
- 不做全文搜索索引（`grep` 逐页文本已够，过早优化）
- 不处理 front matter 的罗马页码（正文足够）

## 3. TDD 用例（先写红测，再实现）

每个模块的关键用例；fixture 一律**合成**（仿真实格式，不整段抄原书）。

### `pages.py`

| 用例 | 输入 | 期望 |
| - | - | - |
| verso 页眉 | `"  12       1 — Introduction to Information Theory"` | `(book=12, ch=1)` |
| recto 页眉 | `"1.2: Error-correcting codes ...      13"` | `(book=13, ch=1)` |
| 两位数章号 recto | `"37.2: Some title      445"` | `(book=445, ch=37)` |
| 无页眉页 | 正文首行 | `None` |
| 误命中防御 | 正文里的 `"see section 1.2: foo"` | `None`（必须整行锚定 + 行尾页码） |

### `chapters.py`

| 用例 | 期望 |
| - | - |
| 连续页序列 → 区间 | 每章一个 `[start, end]`，**区间互不重叠** |
| 无页眉页归属 | 由相邻有页眉页插值，不留空洞 |
| 章号连续性断言 | 缺章 / 章号回退 → 抛异常而非静默 |

### `exercises.py`

| 用例 | 输入行 | 期望 |
| - | - | - |
| 无解答 | `"Exercise 1.5.[1 ] ..."` | `(1, 5, diff=1, sol=None)` |
| 有解答 | `"Exercise 1.6.[2, p.17] ..."` | `(1, 6, diff=2, sol=17)` |
| 带 ▷ | `". Exercise 1.8.[2 ] ..."` | 同上 + 行首点被识别 |
| **上标丢失** | `". Exercise 1.4.      Prove ..."` | `diff=None` 且**计入 `unresolved` 列表**，不静默丢弃 |
| 交叉引用不误命中 | `"as shown in Exercise 1.4, we have"` | 不产出（必须行首锚定） |
| 子题独立难度 | `"(b) [3] Show that ..."` | 归到父题，不新建条目 |

### `markers.py` / `pgm.py`

| 用例 | 期望 |
| - | - |
| P5 头解析（含 `#` 注释行） | 正确取出宽高与 maxval |
| 矩形墨密度 | 全白 → 0；全黑 → 1；半黑 → ≈0.5 |
| 同 y 有 `.` 词 | `recommended`，**且不渲染页面**（快路径） |
| 无 `.` + 空白带 | `none` |
| 无 `.` + 高墨迹 | `especially` |
| y 容差边界 | 相邻两题的标记不串行 |

### 端到端（唯一允许 skip 的一条）

`@pytest.mark.skipif(not Path("book.pdf").exists())` —— 属 Constitution 明列的「跑测试的前提在这台机器上根本不存在」。断言：

- 恰好 **50** 章、区间连续不重叠
- 习题总数 **418**、▷ 计数 **208**
- `especially + recommended + none == 418`
- **锚点回归**：Ex 1.5 / 1.6 / 1.7 = `especially`，Ex 1.8 = `recommended`，Ex 1.4 = `recommended`
- Ch 1 书页区间含 12、13

## 4. 执行步骤

1. `pgm.py` + `poppler.py`（红→绿）
2. `pages.py` + `chapters.py`（红→绿）
3. `exercises.py`（红→绿）
4. **校准 `C` 与老鼠的阈值**：扫全书边距墨迹、按高度分布聚类、肉眼确认 2-3 个 `C` 样本 → 定阈值 → 写进测试。若不可靠，走 §2.4 退路
5. `markers.py`（红→绿）
6. `build.py` + `query.py`，跑一次全量构建
7. 端到端测试（含锚点回归）
8. 把 saved query 链接挂进 `README.md`（PROMPT「附带产物」）
9. `/finish`

## 5. 关键设计决策（供 review 子 agent 参考，勿重复质疑）

- **不引入 pillow / pypdf**：PGM(P5) 格式极简，标准库足够；依赖面越小越好
- **测试用合成 fixture 而非真实书页文本**：既避免测试依赖 gitignored 的 `book.pdf`，也避免把受版权保护的原文成段提交进公开仓库
- **`recommend` 三值枚举而非布尔**：老鼠与 ▷ 是两级，合并成一个布尔会丢信息（根 `CLAUDE.md` 已明确「两者不是一回事，别混用」）
- **老鼠/`C` 二分若不可靠则显式置 `marker_ambiguous` 而非猜**：污染必做题清单的代价高于少一个字段

## 6. 风险

| 风险 | 缓解 |
| - | - |
| 老鼠 / `C` 二分不可靠 | §2.4 退路，显式标注歧义，写进 SUMMARY 局限性 |
| 4% 习题难度上标丢失 | 记入 `unresolved` 列表并在构建产物里可见；必要时用 bbox 邻近搜索补救 |
| 跑页眉在特殊页（Part 分隔、附录）形态不同 | 章号连续性断言会在构建时直接抛错，不静默跳过 |
| 渲染全书 640 页较慢 | 仅对「无 `.` 词」的题所在页按需渲染，并按页缓存 |
