# PLAN —— 学习记录合并视图

## 0. 一句话

`uv run python -m itila.view.build 1` → 产出 `build/view/ch1.html`，一页并排看完第 1 章的全部学习记录，公式已渲染，可跨栏搜索。

## 1. 技术选型（已 spike 验证，非纸面推演）

| 决策 | 选择 | 验证结果 |
| - | - | - |
| 数学渲染 | **Python 端 LaTeX → MathML**（`latex2mathml`），浏览器原生渲染 | 仓库全部 487 条唯一公式，转换失败 **0** |
| markdown | `markdown-it-py` + `mdit-py-plugins` 的 `dollarmath` | 第 1 章 9 个文件 951 个公式 / 41 个表格，端到端失败 **0** |
| 公式与 markdown 的冲突 | 用 `dollarmath` 的 inline rule，在 tokenizer 层优先于强调解析 | `$f^{|n|}(1-f)^{\,7-|n|}$` 的 `_` `*` 不再被当强调符 |

**为什么是 MathML 而不是 MathJax / KaTeX**：

1. **零 JS、零字体、零外部请求** —— 产物可直接发 Artifact（CSP 会 block CDN），也可离线打开，且没有 MathJax 那种「先看到源码再跳成公式」的闪烁。
2. 渲染质量已实测：`\underbrace` 带中文标注、`\begin{bmatrix}`、`\sum` 上下限、`\binom`、`\hat{s}`、`\mathbf` 均正确（截图存 `assets/`）。
3. **已知小瑕疵**（接受，不修）：`|n|` 两侧间距偏宽（`latex2mathml` 把 `|` 当 fence）；`\min_{\text{...}}` 的下标未走 underscript 位。均不影响可读性。

**已知风险**：MathML 依赖系统数学字体。macOS 自带 STIX Two Math，Chrome 109+ / Safari / Firefox 均支持 MathML Core。若在无数学字体的环境下退化，回退方案是改用内联 KaTeX（代价：产物增大约 1 MB）。本轮不预先实现回退。

## 2. 模块结构

```
src/itila/view/
├── markdown.py   # md → HTML 片段（含 LaTeX→MathML）；纯函数，不碰磁盘
├── outline.py    # 从 token 流提取大纲 + 稳定 anchor + 「单元 X」标记
├── chapter.py    # 一章的文件发现与分类（主栏 / 附录 / 缺失）；唯一碰磁盘处
├── template.py   # HTML 骨架 + CSS + JS，自包含
└── build.py      # CLI 编排
```

沿用 round 0 `corpus/` 已验证的形态：**薄 I/O 边界 + 纯函数层** —— 只有 `chapter.py` 与 `build.py` 读写磁盘，其余全吃字符串，因此测试不依赖任何实际文档。

## 3. 关键用例（先写红测）

### `markdown.py`

| # | 输入 | 期望输出 |
| - | - | - |
| M1 | `$x_1$ 与 $x_2$` | 两个 `<math>`，下标不被当强调；`_` 不产生 `<em>` |
| M2 | `$$E = mc^2$$` | `<math display="block">` |
| M3 | 表格单元格内含 `$R_3$` | `<table>` 正常且公式渲染 |
| M4 | `$\this_is_not_latex{{{$` | **不抛异常**；产出 `math-error` 占位并记入 `math_errors` |
| M5 | 正文含 `<script>alert(1)</script>` | 被转义，不产生真标签 |
| M6 | 行内代码 `` `$不是公式$` `` | 不被当公式（代码块内的 `$` 原样） |

### `outline.py`

| # | 输入 | 期望输出 |
| - | - | - |
| O1 | `## 单元 A 预览（1.1 节）` | level=2，anchor 稳定，unit=`A` |
| O2 | 两个同名 `### 小结` | 两个 anchor 不冲突 |
| O3 | 纯中文标题 | anchor 非空、可作 URL fragment |
| O4 | `## 1.2 编解码机制举例: R_3` | unit=`None`（RESTATE 不带单元标记） |

### `chapter.py`

| # | 输入 | 期望输出 |
| - | - | - |
| C1 | 含 4 个主文件的目录 | 主栏按 PREVIEW → RESTATE → INTERROGATION → EXERCISES 固定序 |
| C2 | 缺 `RESTATE.md`（第 2 章进行中） | **不报错**，该栏标 missing |
| C3 | 含 `NOTES-汉明距离与球.md` | 归入附录，可多个 |
| C4 | 目录不存在 | 抛明确异常，不是 `FileNotFoundError` 裸奔 |

**环境无关性**（Constitution 硬要求）：以上全部用内存字符串 / `tmp_path` 构造，不读 `docs/`、不依赖 `book.pdf`、不发网络请求。

## 4. 视图功能

| # | 功能 | 解决什么 |
| - | - | - |
| V1 | 多栏并排，每栏独立滚动，栏可开关 | **主痛点**：VSCode 无法同时 preview 多个文件 |
| V2 | 窄屏（手机）降级为标签页 | 手机上复习 |
| V3 | 每栏 sticky 目录，点击栏内跳转 | 1802 行的导航 |
| V4 | 跨栏搜索：所有栏同时高亮 + 命中计数 + 跳转 | **VSCode 与 Obsidian 都做不到**「四文件同时搜索并各自定位」 |
| V5 | 单元联动：点「单元 C」，含该单元的栏同步跳 | 四份记录的切分粒度不同，需要一个共同坐标 |
| V6 | 亮 / 暗主题跟随系统，可手动切 | —— |

V4 是本视图相对通用编辑器的**唯一不可替代之处**，优先级最高；V5 次之。

## 5. 产物落点

- 输出 `build/view/ch<N>.html`，**加进 `.gitignore`**（与 `book/` 同理：可由源文件完全重生成，入 git 只会制造巨大的二进制式 diff）
- `build/.gitignore` 按 Constitution「按目录拆分」就地维护

## 6. 不做

- 不改任何 `docs/N-*/` 下的学习记录文件
- 不改六步流程与 `CLAUDE.md`
- 不做「编辑」能力 —— 这是只读视图，写作仍在编辑器里
- 不做 MathML 的 KaTeX 回退（见 §1 风险）
- 不做全书跨章视图（先跑通单章）
