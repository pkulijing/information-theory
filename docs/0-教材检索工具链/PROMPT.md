# PROMPT —— 教材检索工具链

> 来自 [#1 教材检索工具链：按章切分、页码映射与习题索引](https://github.com/pkulijing/information-theory/issues/1)
> Labels: `type:feat` `area:infra` `priority:P1`

## 背景

本仓库的学习流程（见根目录 `CLAUDE.md`「六步流程」）里有三步硬依赖「AI 能精确定位原文」：

- **第 0 步 预览**：要给出这一节引入了哪几个新对象 —— 得先读到那一节
- **第 3 步 拷问**：对照原文找出复述里的遗漏与错误，**且必须给页码作为证据**
- **第 4 步 做题**：从本章习题里挑出「必做」的那些

目前手上只有一个 640 页的 `book.pdf`。每次都整本 `pdftotext` 再肉眼翻，慢且无法给出可复核的引用。`CLAUDE.md` 里「引用原书解法必须给页码、不要凭记忆复述」这条，没有工具支撑就形同虚设 —— 而它恰恰是防止 AI 在拷问环节胡编的唯一保险。

## 需求

建立一层薄的检索工具，让后续每一轮开发都能：

1. **按章取原文**：给定章号，得到该章正文文本与起止页码
2. **页码可复核**：任何引用都能落到具体的书页码（不是 PDF 物理页码）
3. **按标记选题**：给定章号，得到该章习题清单，每题带难度、推荐等级、是否需要计算机、解答页码

## 硬约束

- **派生产物不入 git**：`book.pdf` 已 gitignore，其派生文本同理（`book/` 已在 gitignore 中），一切产物必须可由 `book.pdf` 重新生成
- **不新增运行时依赖**：poppler 已是本机既有工具；解析层用标准库完成，不引入 pillow / pypdf 等
- **测试不得依赖 `book.pdf`**：它不在 git 里，CI 与他人 clone 后都没有。解析逻辑必须以「纯函数 + 注入数据」的形态可测；仅一条端到端 integration test 允许在 `book.pdf` 缺失时整体 skip（属「跑测试的前提在这台机器上根本不存在」，是 Constitution 明列的唯一 skip 正当情形）

## 已决

- 教材为 MacKay《Information Theory, Inference, and Learning Algorithms》(2003)，640 页 A4，由 GNU Ghostscript 6.53 产出
- 工具链用 poppler（`pdftotext` / `pdftoppm` / `pdfimages`），已装好（26.08.0）
- 习题标记的五类语义见原书 p.xi，已抄录进根 `CLAUDE.md`

## 待确认 / 本轮要回答的问题

- 五类习题标记中，哪些能从文本层拿到、哪些必须走版面坐标？（**已在 PLAN 阶段实证，见 `PLAN.md` §1**）
- 章节切分依据什么信号最稳？

## 附带产物

- 把 issue 速览的 saved query 链接挂到 `README.md`（Constitution「需求管理」要求，bootstrap 时因尚无 remote 未能完成）
