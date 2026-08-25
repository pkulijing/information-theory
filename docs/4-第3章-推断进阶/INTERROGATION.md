# 第 3 章 拷问记录

> **第 3 步产物，AI 撰写。** 按「错误 / 术语正确性幻觉」组织，
> **每条必须带书页页码作为证据** —— 你可以逐条回原文核我。
>
> **不做原文与复述的 diff。** `RESTATE.md` 是压缩不是默写，把 diff 当遗漏报只会产出噪声。
> 一条「遗漏」要进本文件，门槛是**能指出它已经造成的具体错误**；理由若只有「原文写了」
> 或「第 N 章会用到」，那是索引、该去 `NOTES-*.md` 或下一单元的 `PREVIEW.md`。
>
> 本文件是 `RESTATE.md` 的批改去处。**`RESTATE.md` 是快照，不要拿这里的结论回去把它改对**：
> 概念性错误的正式去处是本文件与根目录 [`MISTAKES.md`](../../MISTAKES.md)。
>
> 页码换算：**PDF 页 = 书页 + 12**（`book/pages.json` 逐页实测，全书一致）。

---

## 单元 A（`About Chapter 3` + §3.1 + §3.2，书页 47-52）

### 主线：两条都落在「似然作为 $\lambda$ 的函数，到底是个什么东西」上

先把边界摆清楚：

| 对象 | 在 $x$ 这条轴上 | 在 $\lambda$ 这条轴上 |
| --- | --- | --- |
| $P(x\mid\lambda)$（似然） | 是密度，积分 = 1 | **什么都不是** —— 一条曲线而已，积分发散 |
| $P(\lambda\mid\{x\})$（后验） | —— | **是密度**，而且它就是本题的答案 |

- **T1**：把似然对 $\lambda$ 的积分认成了边缘概率 —— 那个积分其实发散。
- **T2**：把似然在 $\lambda$ 上的形状读成了「必有峰」—— 而图 3.2 的第三条曲线没有峰。

**两条是同一个事实的两面**：似然在 $\lambda$ 轴上既不必有峰、也不必收敛，因为它压根不是那条轴上的分布。

---

### T1 `[术语幻觉]` A1 把「似然对 $\lambda$ 的积分」认成了边缘概率

Q1 问的是「不是密度的那一种，它**对自己的横轴变量**积分等于多少」。图 3.2 的横轴是 $\lambda$（书页 49 图注：*"the probability density $P(x\mid\lambda)$ as a function of $\lambda$ … When plotted this way round, the function is known as the likelihood of $\lambda$."*），所以问的是 $\int\mathrm{d}\lambda\,P(x\mid\lambda)$。

你答的是「它是 $\{x\}$ 的边缘概率」。**这是两个不同的对象**：边缘概率是

$$P(\{x\})=\int\mathrm{d}\lambda\;P(\{x\}\mid\lambda)\,\underbrace{P(\lambda)}_{\text{少了它就不是}}$$

而且那个积分**发散**，根本不存在（更谈不上「超越函数」）。理由很干净：$\lambda\to\infty$ 时截断指数在窗口上趋于**均匀分布**，$P(x\mid\lambda)\to\frac{1}{19}\,\mathrm{cm}^{-1}$，对任何 $x$ 都一样（为什么会趋于常数，见 T2）；于是 $\int_0^L\mathrm{d}\lambda\,P(x\mid\lambda)\approx L/19$，随截断上限线性增长。数值验算（用 (3.1)(3.2) 直接积）：

| 截断上限 $L$ | $\int_0^L P(x{=}3\mid\lambda)\,\mathrm{d}\lambda$ | $\int_0^L P(x{=}12\mid\lambda)\,\mathrm{d}\lambda$ | $L/19$ |
| ---: | ---: | ---: | ---: |
| $10^2$ | 6.96 | 4.70 | 5.26 |
| $10^3$ | 55.2 | 51.9 | 52.6 |
| $10^4$ | 529.8 | 525.4 | 526.3 |
| $10^5$ | 5267.6 | 5262.0 | 5263.2 |
| $10^6$ | 52636.9 | 52630.3 | 52631.6 |

而 $P(\{x\})$ 显然有限。**一个发散、一个有限，不可能是同一个数。** 顺带堵掉另一条路：即便没有截断、似然真的按 $\frac1\lambda e^{-x/\lambda}\sim\frac1\lambda$ 衰减下去，$\int^{\infty}\frac{\mathrm{d}\lambda}{\lambda}$ 仍是对数发散。**怎么走都到不了「一个有限的边缘概率」。**

**「作者为什么完全不在乎这个值」的答案**：因为**似然在 $\lambda$ 上的归一化根本没有意义**。它不是那条轴上的分布，也从来不单独使用 —— 它永远先乘先验、再整体归一。作者不在乎，不是因为「它是常数所以能约掉」，而是因为**那个积分压根不是任何东西**。真正「是常数所以能约掉」的是 $P(\{x\})$ —— 那是另一个对象，你在紧接着的下一小点里说对了。

---

### T2 `[适用条件]` 「对于固定的 $x$……存在一个峰值」—— 图 3.2 的第三条曲线就没有峰

**你写的**：

> 3.3 的曲面是将 $P(x\mid\lambda)$ 视作……$x,\lambda$ 的二元函数的图像。对于固定的 $\lambda$，它是 $x$ 的简单指数函数；对于固定的 $x$ 稍微复杂……**存在一个峰值**

书页 49 确实说 *"Plotting the same function as a function of $\lambda$ for a fixed value of $x$, something remarkable happens: a peak emerges"*。但书页 50 紧接着就把它限定住了：

> In the case **$x = 12$, the likelihood function doesn't have a peak at all** – such data merely rule out small values of $\lambda$, and don't give any information about the relative probabilities of large values of $\lambda$. So in this case, the details of the prior at the small–$\lambda$ end of things are not important, but **at the large–$\lambda$ end, the prior is important**.

图 3.2 画的正是三条曲线 $x=3,5,12$，第三条**单调上升**、趋于 $1/19$：

| $\lambda$ | 1 | 2 | 5 | 10 | 20 | 100 | $10^3$ | $10^6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $P(x{=}3\mid\lambda)$ | 0.1353 | **0.1840** | 0.1371 | 0.0963 | 0.0738 | 0.0566 | 0.0530 | 0.0526 |
| $P(x{=}12\mid\lambda)$ | 0.0000 | 0.0020 | 0.0227 | 0.0391 | 0.0470 | 0.0518 | 0.0526 | 0.0526 |

#### 为什么会没有峰：$Z(\lambda)$ 也在趋于零，而且同阶

「一定有峰」的直觉是有道理的：$\lambda\to\infty$ 时 $\frac1\lambda\to0$、$e^{-x/\lambda}\to1$，所以原始指数密度 $\frac1\lambda e^{-x/\lambda}\to0$。这一步完全正确，而且能给闭式 —— 未截断的 $\frac1\lambda e^{-x/\lambda}$ 对 $\lambda$ 求导得 $\frac{e^{-x/\lambda}}{\lambda^2}\!\left(\frac{x}{\lambda}-1\right)$，峰**恰在 $\lambda=x$**（数值上 $x=3,5,12$ 的峰分别落在 $3.00$、$5.00$、$12.00$ ✓）。

**但 $Z(\lambda)$ 不是常数**，讨论「$P$ 随 $\lambda$ 怎么变」时不能把它当常数拿掉 —— 这正是你在关键概念第 1 条写下的那句：「需要加一个**与 $\lambda$ 有关**的归一化因子」。而且它趋零的**速度与分子同阶**：

$$Z(\lambda)=e^{-1/\lambda}-e^{-20/\lambda}\;\xrightarrow[\lambda\to\infty]{}\;\Big(1-\tfrac1\lambda\Big)-\Big(1-\tfrac{20}{\lambda}\Big)=\frac{19}{\lambda}$$

于是 $P(x\mid\lambda)=\dfrac{\frac1\lambda e^{-x/\lambda}}{Z(\lambda)}\longrightarrow\dfrac{1/\lambda}{19/\lambda}=\dfrac1{19}$。**分子分母都趋于 0，比值趋于一个正数。** 逐列验算：

| $\lambda$ | 分子 $\frac1\lambda e^{-3/\lambda}$ | 分母 $Z(\lambda)$ | $19/\lambda$ | 比值 $P(3\mid\lambda)$ |
| ---: | ---: | ---: | ---: | ---: |
| $10^1$ | 7.408e-02 | 7.695e-01 | 1.900e+00 | 0.09627 |
| $10^2$ | 9.704e-03 | 1.713e-01 | 1.900e-01 | 0.05665 |
| $10^3$ | 9.970e-04 | 1.880e-02 | 1.900e-02 | 0.05303 |
| $10^6$ | 1.000e-06 | 1.900e-05 | 1.900e-05 | 0.05263 |
| $10^9$ | 1.000e-09 | 1.900e-08 | 1.900e-08 | 0.05263 |

$1/19=0.052631\ldots$ ✓

**物理含义**：$\lambda\gg20\,$cm 时粒子几乎全飞出窗口 —— 分子趋于 0 说的正是这件事。而 $Z(\lambda)$ 除掉的恰恰是「**能被观测到**」这个条件。所以 $P(x\mid\lambda)$ 问的不是「它在 $x$ 处衰变的概率」，而是「**已知它被看见了**，它在 $x$ 处的概率」；$\lambda\to\infty$ 时后者就是窗口上的均匀分布，密度 $\frac1{20-1}=\frac1{19}$。**截断不是「多了一个常数」，它换掉了问题。**

#### 临界点正好是窗口中点 10.5，而且书里点了名

令 $u=1/\lambda$，把上面的展开代进 $\ln P$ 的导数，$u\to0^+$ 时

$$\frac{\mathrm{d}}{\mathrm{d}u}\ln P(\{x\}\mid\lambda)\;\longrightarrow\;N\big(10.5-\bar x\big)$$

$u$ 与 $\lambda$ 反向，故 $\bar x>10.5$ 时 $P$ 在大 $\lambda$ 端**上升**、没有峰。数值扫描（单点）：

| $x$ | 9.0 | 10.0 | 10.4 | **10.5** | 10.6 | 11.0 | 12.0 |
| --- | ---: | ---: | ---: | :---: | ---: | ---: | ---: |
| 峰在 $\lambda=$ | 19.9 | 60.3 | 299.8 | — | — | — | — |
| | 有峰 | 有峰 | 有峰 | 临界 | 无峰 | 无峰 | 无峰 |

判据是**样本均值 $\bar x$**、不是单个 $x$ —— 这正是书页 50 那句话的精确版：*"the details of the prior $P(\lambda)$ become increasingly important as **the sample mean $\bar x$ gets closer to the middle of the window, 10.5**"*。MacKay 只给了定性说法；上面这一步把 **10.5 是从哪来的**算了出来：它是窗口 $[1,20]$ 的中点，因为 $\lambda\to\infty$ 的极限分布是窗口上的均匀分布，其均值就是 $10.5$。图 3.4 的六点数据集 $\{1.5,2,3,4,5,12\}$，$\bar x=4.58<10.5$，故有峰（实测峰在 $\lambda\approx3.70$）✓。

#### 这不是边角情况，它是「第二点」的全部内容

你把四点辩护的第二点压成了「明确的主观假设，可以直接评价合理性」，而原文的第二点是 *"we can **quantify the sensitivity** of our inferences to the details of the assumptions"*（书页 50）—— 能**量化**敏感度，而量化用的例子恰恰就是这三条曲线：峰越不尖，先验越说了算（书页 50：$x=5$ 比 $x=3$ 峰更钝，$\bar x$ 越接近 10.5 先验越重要）；$x=12$ 那条根本没峰，于是大 $\lambda$ 端**完全由先验决定**。

**它直接回答了你的卡点 1。** 做 Ex 3.3 时你问「$\lambda$ 是连续的，取值范围似乎是整个 $\mathbb{R}^+$，先验怎么写？**难道要强行引入一个范围么**」，然后自己引入 $\lambda_{\max}$、取 $P(\lambda)=1/\lambda_{\max}$，并把它当成一个技术性的将就。**它不是将就。** $\bar x>10.5$ 时似然在大 $\lambda$ 端是平的，$\lambda_{\max}$ 取多少就直接搬运多少到答案里。**你的不安是对的，而且比你以为的更有根据** —— 书页 50 那句「at the large–$\lambda$ end, the prior is important」讲的就是你的 $\lambda_{\max}$。

---

### 遗漏：本单元为空

按门槛（「能指出它已经造成的具体错误」）逐条筛过，没有够格单列的。压掉的东西压得对：

- **「$\lambda$ 不是随机变量、概率在这里量化的是信念度」**（书页 50，MacKay 专门写了一段 *"to nip possible confusion in the bud"*）—— 复述里没有，但 A2 把后验当成 $\lambda$ 的密度来处理，处理得完全正确，没有造成任何后果。
- **(3.8) 的显式形式、$\mathcal{H}_1$ 的命名**（书页 51）—— 你在公式里一直在用。
- **开篇 $\hat\lambda$ 估计量的故事**（书页 48）—— 它的作用是给 §3.1 立一个要打的对象，复述里第 4 条「贝叶斯推理的几个优点」承接的就是它。

### 答得好的地方（重考时别一起否掉）

1. **$Z(\lambda)$ 那条完全正确，而且答在点子上。** 你明确写出它「与 $\lambda$ 有关」，并在后验里原样保留成 $[\lambda Z(\lambda)]^N$。$Z$ 之所以不能扔，正是因为它含 $\lambda$、不是常数 —— T2 整节讲的其实就是这句话的后果。
2. **「密度可以直接相乘、因为分子分母的 $(\mathrm{d}x)^N$ 约掉了」这条说对了，而且它正是你做 Ex 3.3 时卡点 2(a) 缺的那半步。** 严格写出来是：贝叶斯定理先对**事件**成立，
   $$P(\lambda\in\mathrm{d}\lambda\mid x\in\mathrm{d}x)=\frac{P(x\in\mathrm{d}x\mid\lambda)\,P(\lambda\in\mathrm{d}\lambda)}{P(x\in\mathrm{d}x)}$$
   三项都是**有限的真概率**（不是零测度的单点）。把每项写成「密度 × 微元」：左边 $P(\lambda\mid x)\mathrm{d}\lambda$、分子 $[P(x\mid\lambda)\mathrm{d}x][P(\lambda)\mathrm{d}\lambda]$、分母 $P(x)\mathrm{d}x$；两边的 $\mathrm{d}\lambda$ 对消、分子分母的 $\mathrm{d}x$ 对消，剩下的就是密度形式的贝叶斯公式。**「单个值的测度是零」一点问题都没有 —— 你从头到尾算的都是小区间的概率，只是最后把 $\mathrm{d}x$ 约掉了。** 另外留意 $\mathrm{d}\lambda$ 是**穿过去**的、不是被约掉的：后验之所以是 $\lambda$ 的密度，全靠它。
3. **A2 是本单元答得最好的一问。** 答案是密度不是数、取法不唯一、并且**当场把它接到 Ex 3.5 的众数与均值上** —— 这个连接原文没有明写，是你自己搭的。
4. **A3 三问全中。** 众数 $F_a/(F_a+F_b)$ 推对，还认出它就是「按频率估概率」的做法；「$F_a$ 与 $F_b$ 差别越大差得越远、有一个为 0 时最远」也对 —— 代数上 $\frac{F_a}{F}-\frac{F_a+1}{F+2}=\frac{F_a-F_b}{F(F+2)}$，固定 $F$ 时确实由 $|F_a-F_b|$ 单调控制，极值 $\frac{1}{F+2}$ 恰在 $F_b=0$ 处取到。
5. **把 Laplace 规则挂到四点辩护的第四点上，是这份复述里最好的一处结构性连接。** 书页 52 的 (3.13) 前面写的正是 "By the sum rule"，而 (3.7) 就是那条 sum rule 的一般形式。**你把相隔一节半的两个东西认出来是同一件事** —— 这比复述出它们本身值钱得多。

---

## 单元 B（§3.3 + §3.4 + §3.5 正文，书页 52-57）

### 主线：结构抓得很准，两条问题都出在「比较」这个动作的细节上

关键概念第 2 条是本章到目前为止最好的一段 —— 你不是复述 evidence 的定义，是**自己把书页 53 那个方框推了出来**：分母相同、先验相同 → 只需比两个似然 → 而这两个似然正是上一层推断里的归一化常数。MacKay 是直接告知，你走的是推导。

两条问题分别是：**比的到底是哪个量**（T1），以及**两种写法是不是同一个量**（T2）。

---

### T1 `[术语幻觉]` A3 用「拟合能力」解释了 evidence —— 而 evidence 是平均，不是取最大

**你写的**：

> 因为多了一个可调的参数 $p_a$，它可以任意取值，比如 $p_a=1/6$ 时就与 $H_0$ 等价了。这与深度学习中的经验规律一致：少参数模型的结果一定可以用多参数模型拟合。

**这段话本身没错，但它论证的是另一件事。** 「$H_1$ 包含 $H_0$ 作为特例，所以拟合不会更差」说的是**最大似然**：$\max_{p_a}P(\mathbf{s}\mid p_a)\ge P(\mathbf{s}\mid p_0)$。而 (3.21)-(3.22) 比的是 **evidence**，evidence 是**对先验的平均**（$\int\mathrm{d}p_a\,P(\mathbf{s}\mid p_a)P(p_a)$），不是最大值。

**它证明得太多了，而反例就印在你刚读的表 3.5 上。** 如果「嵌套 ⇒ 不会更差」是理由，那 $H_1$ 就该**永远不输**。把两种算法并排放：

| $(F_a,F_b)$ | evidence 比（表 3.5） | 最大似然比 $\frac{\max_{p_a}P(\mathbf{s}\mid p_a)}{P(\mathbf{s}\mid p_0)}$ |
| --- | ---: | ---: |
| $(5,1)$ | 222.2 | 625 |
| $(3,3)$ | 2.67 | 5.83 |
| $(2,4)$ | **0.71** | 1.64 |
| $(1,5)$ | **0.356** | **1.00** |
| $(0,6)$ | **0.427** | **2.99** |
| $(0,20)$ | 1.83 | 38.3 |

最大似然那一列**永远 $\ge1$**（嵌套的必然结果，你说的那条规律），而 evidence 那一列有四行小于 1。$(0,6)$ 那一行两者**方向相反**：按拟合，$H_1$ 赢 3 比 1；按 evidence，$H_1$ 输 2.3 比 1。**差出来的那个因子就是 Occam 因子** —— $H_1$ 为了能拟合所有 $p_a$，必须把先验概率摊薄到整个 $[0,1]$ 上，摊薄本身要付费。

#### 那么正确的理由是什么

也是「平均」，但要往另一个方向用。在 $\mathcal{H}_1$（均匀先验）下算一下计数的分布：

$$P(F_a\mid F,\mathcal{H}_1)=\binom{F}{F_a}\int_0^1\!\mathrm{d}p_a\,p_a^{F_a}(1-p_a)^{F_b}=\frac{F!}{F_a!F_b!}\cdot\frac{F_a!F_b!}{(F+1)!}=\frac{1}{F+1}$$

**与 $F_a$ 无关 —— 是均匀分布。**（数值验算：$F=6$ 时每个计数都是 $0.142857=1/7$；$F=20$ 时都是 $1/21$。）

于是 $\dfrac{P(\mathbf{s}\mid F,\mathcal{H}_1)}{P(\mathbf{s}\mid F,\mathcal{H}_0)}=\dfrac{1/(F+1)}{P(F_a\mid F,\mathcal{H}_0)}\ \ge\ \dfrac{1}{F+1}$。

一句话：**$\mathcal{H}_1$ 把概率均摊给了 $F+1$ 种可能的计数，所以没有哪个数据在它下面比 $1/(F+1)$ 更不可能；而 $\mathcal{H}_0$ 把概率押在一个计数附近，偏离它的数据可以指数地不可能。** 输的上限一个是 $\log F$、一个是线性于 $F$ —— 这正是 Ex 3.6 要你证的那句（本轮不做，但理由就是这个）。

#### 同一处还漏了一个不对称

关键概念第 2 条写「这个新问题下的似然，正是**两个假设各自**的贝叶斯推理问题中的边缘概率」。$\mathcal{H}_0$ 那边没有「上一层推断」可言 —— 书页 53：*"The evidence for model $H_0$ is very simple because this model **has no parameters to infer**"*，(3.20) 里连积分号都没有。书页 53 方框里的 *"**usually** the normalizing constant of an earlier Bayesian inference"* 那个 usually 就是为此留的。

**这不是一条独立的疏忽，它就是 T1 的根**：两个模型的地位本来是不对称的（一个要对参数积分、一个不用），把它们说成同一种东西，「为什么 $H_1$ 输不了大的」就只剩「参数多所以能拟合」可讲了。

---

### T2 `[概念倒置]` 两处把「形式不同」判成了「实质不同」，而两处其实都等价

方向相反，病根相同 —— 在下判断之前没有先验算一次「这两个写法是不是同一个东西」。

#### 露头 1：把自己 Ex 3.4 的做法判成了 ad hoc

**你写的**：

> 我是比较后验与先验，这并不是标准的贝叶斯分析，有点 ad hoc 了。

**它一点都不 ad hoc，而且与作者的做法严格等价。** 把贝叶斯定理写成**几率形式**（odds form）：

$$\underbrace{\frac{P(S\mid D)}{P(\bar S\mid D)}}_{\text{后验几率}}=\underbrace{\frac{P(D\mid S)}{P(D\mid \bar S)}}_{\text{似然比}}\times\underbrace{\frac{P(S)}{P(\bar S)}}_{\text{先验几率}}$$

分母 $P(D)$ 在取比时消掉了。而概率与几率是单调对应的，所以

$$P(S\mid D)<P(S)\iff \text{后验几率}<\text{先验几率}\iff \text{似然比}<1$$

**三者是同一句话。** 你算的 $P(A\mid R)-P=\frac{P(P-1)}{6-P}<0$ 与作者的 $\frac{1}{2p_O}=0.83<1$，不是「我的野路子 vs 作者的正路」，是同一个判据的两种写法。这也是书页 55 那段话的结构：*"The prior in this problem is the prior probability ratio between the propositions $S$ and $\bar S$… Our task here is just to evaluate the contribution made by the data $D$, that is, the likelihood ratio"* —— 先验几率 × 似然比，作者把它拆成两半，正是因为它们本来就是相乘的两个因子。

**代价是实打实的**：你据此准备把一个**正确、而且更强**的做法丢掉。更强在哪：似然比 $<1$ 只说「数据不利」，你那一版直接给出「对**任意**先验 $P\in(0,1)$，后验都严格小于先验」。判卷时说过一次，这里再落一次盘。

**而且几率形式马上就要用**：Ex 3.11（Mrs S 案）律师的诡辩、Ex 3.15（欧元硬币）的 `[Hint: see equation (3.22)]`，两道题的骨架都是「先验几率 × 似然比」。

#### 露头 2：判作者的 (3.28) 「没有准确地使用排列组合」

**你写的**：

> 我认为作者写得并不准确，他没有准确地使用排列组合，也没有计算其他血型的概率。尽管化简之后的结果是一样的……

**书页 56 的题设里有一句你没算进去**：*"the general case where $n_O$ blood stains of individuals of type O are found, and $n_{AB}$ of type AB, **a total of N individuals in all**"* —— 这句话把 $n_O+n_{AB}=N$ 钉死了。代进你自己的式子看：

$$C_N^{n_O}\,C_{N-n_O}^{n_{AB}}=\frac{N!}{n_O!\,n_{AB}!\,(N-n_O-n_{AB})!}\ \xrightarrow{\;n_O+n_{AB}=N\;}\ \frac{N!}{n_O!\,n_{AB}!}$$

而 $(1-p_O-p_{AB})^{N-n_O-n_{AB}}=(\cdot)^0=1$。**这正是 (3.28) 逐字的样子。** 所以不是「化简之后结果一样」，是**在他声明的题设下两个式子逐项相同**，他的组合系数就是精确的多项式系数、不是省略版。

（$1-p_O-p_{AB}$ 那一项也不是漏掉：作者写 "There may be other blood types too" 说的是**人群里**还有别的血型、故 $p_O+p_{AB}<1$；但**现场的 $N$ 处血迹**已被题设限定为只有 O 和 AB 两种。）

**你的推广本身是对的、而且有价值** —— 见下面「答得好的地方」。问题只在那句判词：那是**推广**，不是**勘误**。

---

### 遗漏：本单元为空

按门槛筛过，没有够格单列的。图 3.6 的模拟走势、书页 55 关于陪审团与上诉法官的那段议论、书页 56 的三段直觉解释（Alberto / 99% / 十个血迹），复述里都没有，也都没有造成可指认的后果 —— 尤其第三段的结论（似然比只看「现场比例 vs 人群比例」）你在 A4 里已经完整答出来了。

### 答得好的地方（重考时别一起否掉）

1. **关键概念第 2 条把书页 53 的方框推了出来，而不是抄下来。** 「分母相同、先验相同 → 只需比似然 → 这个似然就是上一层的归一化常数」这条链是你自己搭的。
2. **(3.28)-(3.30) 的完整多项式版本逐项推对，而且比书上更一般。** 核过：$\bar S$ 那边 $C_N^{n_O}C_{N-n_O}^{n_{AB}}=\frac{N!}{n_O!n_{AB}!(N-n_O-n_{AB})!}$ ✓；$S$ 那边 $C_{N-1}^{n_O-1}C_{N-n_O}^{n_{AB}}=\frac{(N-1)!}{(n_O-1)!n_{AB}!(N-n_O-n_{AB})!}$ ✓；相除时其余因子全消，剩 $\frac{n_O/N}{p_O}$ ✓。
   **而且你这一版才真正撑起了 MacKay 在书页 56 末尾下的那个断言** —— *"There is no dependence on the counts of the other types found at the scene, or their frequencies in the population."* 在他自己的题设下现场只有两种血型，「其他类型」就只有 AB 一种；**你的版本允许现场出现第三、第四种血型，结论仍然成立**，而这才是那句话字面的意思。
3. **A2 完全正确**：$(1,5)$ 最偏向 $\mathcal{H}_0$，因为它恰好是 $1:5$、正中 $\mathcal{H}_0$ 的预期。
4. **A4 全对，而且翻译得比公式好**：「现场比例 vs 人群比例」，与其他血型的计数和频率无关；$N=2$、$n_O=1$、$p_O=0.6$，现场比例 $0.5<0.6$，故减轻嫌疑。$\frac{0.5}{0.6}=0.833$ ✓。
5. **$\mathcal{H}_0$ 下标含义记对了**（自由参数个数，书页 52 方括号），这个约定后面会一直用。
