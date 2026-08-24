# 第 2 章 提交前 review 记录

> 每次 commit 前由 `/review-loop` 自动跑，独立 context 的子 agent 编队审、修、跑验证、复审。
> 本文件只记**结论与证据**，不复述过程。

---

## 5a `entropy` 包（2026-08-24）

**编队**：默认档 —— 3 个 `code-reviewer` 并行审角度 ①②③，orchestrator 汇总去重打分。
**运行验证**：`uv run pytest tests/entropy -q`，`uv run ruff check`。

### 报了 2 条，都修了

#### R1 · `expectation` 对零概率结果照样求值 $f$（角度 ①）

`src/itila/entropy/ensemble.py`。`entropy()` 按书页 32 的 $0\times\log(1/0)\equiv0$ 过滤了零概率项，
但通用的 `expectation(f)` 没有 —— 而 $f$ 在零概率点常常无定义。实测两种炸法：

```
Ensemble.binary(0.0).entropy()                       -> 0.0
Ensemble.binary(0.0).expectation(...h...)            -> nan        # 0.0 * inf
Ensemble(["a","b","c"],[.5,.5,0]).expectation(1/P)   -> ZeroDivisionError
```

**后果不止于难看**：`test_熵就是信息量的期望` 把「$H$ 是 $h$ 的期望」当可执行契约来断言，
而那条断言只覆盖了无零概率的表 2.9，契约在含零概率的系综上悄悄失效、任何测试都不会红。
第二种炸法更直接命中 Ex 2.22：$\mathbb{E}[1/P(x)]$ 正是那道题的函数。

**修**：`expectation` 加 `if p > 0.0`，关键是它必须让 $f$ **根本不求值**（惰性），只跳过乘积不够。
补 3 条测试，复审 agent 实测确认三条在未修实现下**真的会红**（`nan`／`nan`／`ZeroDivisionError`），
不是假绿。

**顺带定死一条设计**：`entropy()` 不复用 `expectation()`。那条等式是要被测试验证的**命题**，
让实现依赖它就变成同义反复。

#### R2 · `JointEnsemble` 的容差承诺没贯穿到自己的方法（角度 ①，置信 85）

`src/itila/entropy/joint_ensemble.py`。`__init__` 收 `tol` 做归一校验，
`marginal_x/y` 却硬编码 `tol=1e-9` 重建 `Ensemble`。于是：

```python
j = JointEnsemble({...}, tol=1e-3)   # 构造成功，和 = 1.00005
j.marginal_x()                       # ValueError: 与 1 相差超过容差 1e-09
```

一个按自身声明的容差构造成功的对象，被自己都不知道存在的更紧容差否掉。
**这条路径在本仓是真会走到的** —— 表 2.9（和 1.0002）与截断的 Zipf 律（和 1.0000043）
都是放宽容差构造的先例。

**修**：存 `self._tol`，两个 `marginal_*` 透传。补一条回归测试，复审实测未修实现下会红。

**同型排查（复审 agent 用探针判定，非直觉）**：`conditional_x_given_y` 与
`Ensemble.decomposed_entropy` 都**不是**同一个 bug —— 它们除以自己算出的组内和，是**自归一**操作，
不继承父分布的归一残差，实测和精确为 1。故 `Ensemble` 不存 `_tol` 是安全的。

### 复审结论

角度 ①②③ 三条复审全部 clean。三闸并过：

| 闸 | 结果 |
| --- | --- |
| A 运行验证 | `pytest tests/entropy -q` → 61 passed；`ruff check` → All checks passed |
| B 高置信 correctness finding | 无幸存 |
| C 已定前提被重复质疑 | 无 |

**review clean ✅**，1 轮收敛。

### 复审顺带验过的东西（不是 finding，但值得留档）

角度 ② 手算复核了这几个数，确认测试里的双向断言**都不是恒真**：

| 断言 | 实测 | 落点 |
| --- | --- | --- |
| 表 2.9 归一和 | 恰好 1.0002 | `abs=1e-3` 内，不掩盖真错误 |
| Zipf 截断和 | 1.0000043008 | 落在 `abs=1e-5` 内、`abs=1e-7` 外 ✓ |
| Zipf 每词熵 | 9.71625847652072 | 与 `approx(9.71626, abs=1e-4)` 吻合 |
| Example 2.13 与 $\log 30$ 之差 | 0.0234631 | 落在 `abs=0.03` 内、`abs=0.02` 外 ✓ |

### 一条诚实的局限

角度 ③ 两次都指出：这批文件是本轮新增的 untracked 文件，**没有可查的分步提交历史，
无法从代码本身核实「是否先写红测」这一过程性事实**，故它不作为 finding 报出。
实情是先写测试跑到 collection error（模块不存在）再实现 —— 那是红，但不是逐条断言级的红。
R1 / R2 的两次修复走的是严格的红→绿，且由复审 agent 实测证过。

---

## 5b `inference` 包（2026-08-24）

**编队**：默认档 —— 3 个 `code-reviewer` 并行审角度 ①②③。
**运行验证**：`uv run pytest -q`（全仓），`uv run ruff check`。

### 报了 3 条，都修了

#### R3 · $N$ 上千时 `posterior_density` 直接崩（角度 ①）

`src/itila/inference/beta_bernoulli.py`。归一化常数 $B(a,b)$ 先算出来、再取 `log`，
而它在 $N$ 上千时**下溢为 0**：

```
B(501,501) = 3.696e-303
B(601,601) = 0.0            # float64 最小正规数约 2.2e-308
posterior_density(0.5, 600, 600) -> ValueError: math domain error
```

**炸的不是结果，是中间那一步** —— 那一点的峰值只有 **27.66**，完全在可表示范围内。
而且同参数下 `posterior_mean` / `posterior_mode` / `predictive_head` 都算得出，
形成「四个方法只有一个会炸」的不一致契约。这个量级也不离谱：书里 Ex 2.8 本身就用到 $(300,29)$。

**修**：`_beta_function` → `_log_beta_function`，**直接返回 lgamma 的组合**，
`posterior_density` 全程留在 log 域，不 `exp` 完再 `log` 回去。公开的 `beta_integral`
仍返回积分本身（它对大参数下溢为 0 是**真值**，不是坑）。

回归测试钉了两个数：峰值 27.6568（`abs=1e-4`），外加一条**独立推导的第二意见** ——
大 $N$ 下 Beta 后验趋于正态，峰值 $\approx1/\sqrt{2\pi\sigma^2}=27.674$。
复审 agent 专门核了这条第二意见不是摆设：容差 `rel=1e-3` 只有真实差距（$6.2\times10^{-4}$）的 **1.6 倍**，
够容纳正态近似本身的系统偏差，又拦得住「漏了个因子」这种量级的错。

#### R4 · 非有限似然静默穿透三层（角度 ①）

`_weights` 只拦 `lik < 0.0`。似然为 `inf` 时：

```
h.posterior(lambda u: inf if u=="a" else 1.0)  ->  后验 (nan, 0.0)，熵 0.0，全程不报错
```

**NaN 与任何数比较都是 `False`**，于是它

1. 穿过 `Ensemble.__init__` 的 `any(p < 0.0)`；
2. 穿过 `abs(total - 1.0) > tol`；
3. 穿过 `entropy()` 里的 `if p > 0.0`（那一项被静默跳过）。

三道本该拦住它的闸全部对它恒假，最后只表现为一个**偏低却不报错**的熵。
`_weights` 已经在防 `lik < 0.0` 了，说明防御意图在，漏的是同一意图下的另一半。

**修**：`_weights` 与 `Ensemble.__init__` 各加一道 `math.isfinite`，且在 `Ensemble` 里
**排在另外两道之前**（顺序要紧：晚一步就被绕过去了）。

**同型排查**：复审 agent 指出 `JointEnsemble.__init__` 有同一个洞（按纪律它没报成 finding，
因为不在当轮 diff 里）。**已一并堵上**，红测先行。这条修复是照着已被两轮 review 看过的
`Ensemble` 版本抄的，且全量测试绿，**但它本身没有再单独过一轮 review** —— 如实记在这里。

#### R5 · 出处声明失实（角度 ③）—— 这条不是代码问题，但值得单列

`tests/inference/test_discrete_hypotheses.py` 的模块 docstring 写着
「期望值来源：书上直接印出的数……**与人类的解答**」，而 `TestLikelihoodPrinciple`
断言的两个 $1/3$ **是 AI 从书页 31 的题面推出来的，不是人类记录下来的答案**。

人类对这两题的记录是「太简单了，我直接写在书上了，没有进一步写的必要」
（`EXERCISES.md` 该节），仓库里没有可对照的数字。

**为什么这条要紧**：PLAN §4.6 对 I4 的原话是「**I4 尤其要紧** —— Examples 2.10/2.11
连解答页都没有，代码算出来的数就是唯一的第二意见」。这套流程的前提是存在一份
**独立于代码**的人类算出的数；没有它，这条测试只证明「代码算出的后验与题面自洽」，
不证明「代码与一份独立算出的数相符」。**两者的差别正是本仓库对 AI 最主要的防线。**

**修**：改写两处 docstring 说实话。**代码没动** —— 该动的是声明，不是实现。

**后续（`/finish` 时）**：人类口头确认书上写的两个数就是 $1/3$，缺口关闭，
`EXERCISES.md` 该节已补判卷。**但补法本身暴露了机制的缝** —— 这次靠的是「人还在、还记得」；
真正的解法是「只要一道题没有解答页，人类的数就必须落盘」，已写进 `SUMMARY.md` §3.2。

### 复审结论

角度 ①② 两条收敛复审全部 clean，且都**逐条验证了三条新测试在未修实现下真会红**
（临时改回旧实现跑出 `DID NOT RAISE` / `math domain error`，再字节级 `diff` 自证复原）。

| 闸 | 结果 |
| --- | --- |
| A 运行验证 | `uv run pytest -q` → 266 passed（全仓，含 corpus）；`ruff check` → All checks passed |
| B 高置信 correctness finding | 无幸存 |
| C 已定前提被重复质疑 | 无 |

**review clean ✅**，1 轮收敛（+ 1 轮收敛复审）。

### 复审顺带独立重算过的东西

角度 ② 不信任测试自身的断言，从书上题面把所有数重算了一遍：
式 (2.18) 的 0.16、式 (2.15) 的 0.059、图 2.6 的十一格、证据 0.083、
式 (2.31) 的 0.333、Comment 段的 0.3、Examples 2.10/2.11 的两个 $1/3$、
Ex 2.8 的四个数、`beta_integral` 在 $(0,0)$–$(10,10)$ 全部 121 组与阶乘形式逐位一致。
边界另测了 `heads=tails=100000`（峰值 356.826，有限）与形状参数 $10^{-3}$ / $10^{6}$。

### 一条写代码时自己踩的坑（不是 review 报的，但同类）

`BetaBernoulli` 的实例属性 `self._beta`（先验参数 $\beta$）与一个同名的
`@staticmethod` 撞车，**方法被那个 float 静默遮蔽**，`ruff` 全过、直到真跑起来才炸
`'float' object is not callable`。已改名 `_log_beta_function` 并在 docstring 里写明理由。

**这正是「闸 A 排在闸 B 之前」的实例**：lint 只证明静态无错，证明不了行为。
