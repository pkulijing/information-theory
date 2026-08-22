# REVIEW —— 学习记录合并视图

提交前 review 的完整留痕。**本轮 review 的产出远超预期，值得单独记一笔：16 条 finding 里 11 条是真 bug，而它们几乎全部落在同一个地方 —— 那 190 行没有自动化测试的前端 JS。**

## 第 1 轮 · 重档编队（5 个 reviewer，独立 context）

判档理由：横跨 5 个模块的编排装配，且约 190 行前端 JS 无自动化覆盖，按 `/review-loop`「拿不准偏向升重档」走重档。

去重打分后 11 条，全部修复：

| # | 来源角度 | 置信 | 问题 | 修法 |
| - | - | - | - | - |
| 1 | ①、⑤ 独立报出 | 85 | **跨文件 anchor 重名**：`render()` 内 `seen` 每次新建，两份记录各有 `## 小结` 就产出相同 `id`，而目录点击走 `getElementById`（只返回第一个）→ 点拷问栏的目录**静默跳到预览栏** | `render(text, seen)` 接受外部去重表，`build_chapter` 一份贯穿全部主栏与附录；目录点击改为栏内 `querySelector` 作结构性双保险。补 3 条测试 |
| 2 | ⑤ F1 | 92 | **resize 往返后栏选择被重置为全开**：`layout()` 宽→窄清 `hidden`，窄→宽不写回 | 加 `wideHidden` 快照，进窄屏存、回宽屏回填 |
| 3 | ⑤ F3 | 88 | **debounce 未到期按 Enter 用陈旧 marks**：跳到不含搜索词的位置、计数是旧的，180ms 后再跳一次 | 加 `lastNeedle`，Enter 先 `clearTimeout` 再比对 |
| 4 | ⑤ F2 | 85 | **窄屏单元联动对非当前 tab 静默失效**：判 `hidden` 而窄屏真源是 `.active`，对 `display:none` 调 `scrollIntoView` 是 no-op | `scrollTo_` 记 `_pending`，切 tab 时 `flushPending` 补滚 |
| 5 | ③ | 85 | 相对 import 违反 `playbooks/python.md` §3.2 | 全改绝对 import |
| 6 | ③ | 80 | 测试注释引用 `PLAN.md §X`，违反同 playbook §3.4 禁用清单 | 去掉编号标记 |
| 7 | ④ | 80 | `pyproject.toml` 重复注释块（编辑残留） | 删一段 |
| 8 | ⑤ F5 | 62 | `--topH` 不重算：搜索让顶栏换行 → 栏底一截被 `overflow:hidden` 裁掉且滚不到 | 改用 `ResizeObserver` |
| 9 | ⑤ F6 | 58 | IME 组字期间触发全页搜索（本仓主要搜中文） | `composing` 标志 + composition 事件 |
| 10 | ② | 55 | `<title>` 未转义（同一变量两行内一处转义一处不转义） | 补 `html.escape` |
| 11 | ⑤ F7 | 35 | `toLowerCase()` 长度不守恒致索引错位，**就地损坏正文且不可逆** | 不守恒时退化为大小写敏感 |

第 8-11 条置信低于 80 的阈值，本可不修；实际都修了，因为修复成本均为一到几行，而后果（尤其第 11 条）与概率不成比例。

**第 5、6 条暴露了一个流程违规**：写这个 Python 模块之前**没读 `playbooks/python.md`**，而项目 `CLAUDE.md` 的触发表明确要求「命中触发条件就在动手之前 Read」。事后补读全文并自查了 §3.1 / §3.3 / §3.7 与测试章各条（其余合规）。

## 第 2 轮 · 复审（2 个 reviewer，范围收窄）

**A 组（Python 侧）clean** —— 第 1、5、6、7、10 条逐条核实已消除，无新问题。

**B 组（前端 JS，`code-reviewer-deep`）报 5 条新问题，其中 3 条是第 1 轮修复自己引入的：**

| # | 置信 | 问题 | 修法 |
| - | - | - | - |
| N1 | 90 | **`wideHidden` 快照不吸收窄屏期间的选择**：附录栏初始 `hidden`，而窄屏搜索命中附录是高频路径（PLAN / SUMMARY 都在里面）；用户在窄屏读着附录、一拉宽窗口那栏就消失，`#hits` 还显示着「3 / 12」却找不到高亮 | 加 `keepVisibleInWide()`，窄屏切 active 时写进快照 |
| N2 | 85 | **`_pending` 无任何失效路径**：`layout()` 切宽屏不清、`step()` 切 active 绕过 `setCol` 也不清。最易撞的序列：点单元 C 再点 D（某栏有 C 无 D）→ 切到那栏被拽回 C，与顶栏高亮的 D 自相矛盾 | 加 `clearPending()`，在 `layout()`、`step()`、换单元三处调用 |
| N4 | 85 | **第 3 条只修了一半**：`clearTimeout` + `lastNeedle` 校验只加在 Enter 上，**F3 原样未修**，同一 bug 换个入口 | 抽出 `findNext(d)` 供两处共用 |
| N5 | 60 | `compositionstart` 未 `clearTimeout`，切 IME 前遗留的 debounce 仍会带着含预编辑文本的半成品串跑一次全页搜索 | 补 `clearTimeout` |
| N3 | 45 | `flushPending` 在 rAF 之前就置 null，同帧内二次切 tab 会静默吞掉待滚请求 | 置 null 移进 rAF 回调并复查 active |

## 第 3 轮 · 修复后的验证（⚠ 未经独立 context 复审）

`/review-loop` 的编队上限是 2 轮，已用满。第 2 轮的 5 条修复因此**没有再经过独立 context 的 reviewer**，只由主会话自行验证。

之所以仍然修而不是留痕放行：N1 / N2 / N3 是第 1 轮修复**自己引入**的新 bug，N4 是明确的**半成品**（同一 bug 只修了一个入口）—— 这不是「边际问题值不值得修」的取舍，留着等于交付一个在某些路径上比修复前更糟的版本。这不属于 skill 要防的振荡或发散：两轮的 finding 没有重叠，是收敛过程。

验证手段与结果：

- **Python**：203 条测试全绿、`ruff check` / `format` 通过
- **前端自检脚本**（`assets/前端回归自检.js`）：宽屏 **15/15 通过**，1 项因只在窄屏有意义而**显式跳过**（宽屏下 `_pending` 恒为 null，断言会恒真 —— 那是假绿，故改成报跳过）
- **窄屏专项**：N2 的两条序列（换单元后无残留 pending、搜索经 `step()` 也清 pending）实测通过；N1 的「窄屏读附录 → 拉宽后仍在」实测通过
- **回归**：确认 N1 的修复没有破坏第 2 条 —— 窄屏**只是路过**（未切 tab）时宽屏选择原样保留，窄屏**切过 tab** 的栏回宽屏时可见，两者语义正交

**遗留风险**：第 3 轮的 5 条修复只有主会话自己看过，且前端 JS 本就没有自动化测试网。下次动 `template.py` 的 JS 时，请先跑一遍 `assets/前端回归自检.js`（含末尾打印的 2 项手工步骤）。

## 这一轮 review 教给项目的事

**11 条真 bug 里有 9 条在前端 JS，而这一层恰恰是唯一没有自动化测试的一层。** 更值得注意的是它们的形态：几乎全是**静默失效** —— UI 自洽、控制台无报错，用户只会觉得「它自己乱跳」。这类问题不会有人来报 bug，只会让人默默不再用这个工具。

Python 侧 43 条测试挡住的是「生成什么 HTML」，一条也碰不到「这些 HTML 在浏览器里怎么动」。测试覆盖的边界在哪里，bug 就堆在哪里的另一侧。
