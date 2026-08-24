# 第 2 章 拷问记录

> **第 3 步产物，AI 撰写。** 按「错误 / 术语正确性幻觉」组织，
> **每条必须带书页页码作为证据** —— 你可以逐条回原文核我。
>
> **不做原文与复述的 diff。** `RESTATE.md` 是压缩不是默写，把 diff 当遗漏报只会产出噪声。
> 一条「遗漏」要进本文件，门槛是**能指出它已经造成的具体错误**；理由若只有「原文写了」
> 或「第 N 章会用到」，那是索引、该去 `NOTES-*.md`。
>
> 本文件是 `RESTATE.md` 的批改去处。**`RESTATE.md` 是快照，不要拿这里的结论回去把它改对**：
> 概念性错误的正式去处是本文件与根目录 [`MISTAKES.md`](../../MISTAKES.md)。
>
> 页码换算：**PDF 页 = 书页 + 12**（已按 `book/pages.json` 逐页实测，全书一致）。
> **章首页不印页码**，故书页 22、67 这类在 `query page` 里查不到，只能按 PDF 页定位。

---

## 单元 A（2.1 + 2.2 节，书页 22-26）

### 主线：你不喜欢的两处我认，但真正的问题在你觉得顺理成章的地方

这一单元你写下三处「不喜欢」，其中两处**批评成立、我认**（见 P2、以及下面第零节）。
但那三处都不是本单元的漏洞所在。

漏洞在你写得最顺、最没有犹豫的地方：**Cox 公理你整条写成了「概率」的性质，而原文三条全部是
「信念度 $B(\cdot)$」的性质。** 这个替换一旦发生，Box 2.4 的整个论证就变成了循环 —— 它本来是
一座桥，左岸是「不是概率的东西」，右岸才是概率；换成 $P$ 之后两头成了同一岸。

而这恰好是你在问题 3 里**没有填的那个空**。你转去讨论「公理 vs 定义」了 —— 那个讨论本身很好、
甚至比原文走得远（P1），但它盖住了填空，于是替换没被自己抓住。

---

### 一、我问的问题，有一处没答全

#### Q1. 问题 1 的第二问：MacKay「冒着惹恼纯粹主义者的风险」具体简化了什么

预览问的是：「他**具体简化了什么**？（他自己举了至少两处，一处在章首页最后一句，
一处在 2.1 节的 'Abbreviations' 段。）」

你答了 Abbreviations 那处（$P(x=a_i)$ 可写作 $P(a_i)$ 或 $P(x)$，书页 22）✓。
**章首页那处没答**：

> 书页 22 最后一句：'For example, if something is "true with probability 1", I will usually
> simply say that it is "true".'

**这一处值得单拎，不是因为书上写了，而是因为它是一张后付的账单**：概率 1 $\neq$ 必然。
第 4 章的典型集整个建在「概率趋于 1、但永远不是 1」上；从 2.3 节的弯硬币起进入连续参数之后，
「概率 0 的事件照样发生」是常态（任何单点都是概率 0）。MacKay 这句话是**提前声明他要把这个
区别含糊掉** —— 等于给了你一个坐标：以后读到他用词不严的地方，多半就是这里松的。

---

### 二、错误

#### W1. Cox 公理：你写的三条全是关于「概率」的，原文三条全是关于「信念度 $B(\cdot)$」的

你写的是：

> 概率有序（可比较大小）；命题与其反命题的概率具有相关性；条件概率的成立

原文 Box 2.4（**书页 26**）：

- **Axiom 1**：**Degrees of belief** can be ordered … *[Consequence: **beliefs can be mapped onto
  real numbers**.]*
- **Axiom 2**：The degree of belief in a proposition $x$ and its negation $\bar x$ are related.
  **There is a function $f$ such that** $B(\bar x) = f[B(x)]$.
- **Axiom 3**：… **There is a function $g$ such that** $B(x,y) = g[B(x \mid y),\, B(y)]$.

**为什么这个替换是致命的**：Box 2.4 的题注第一句是

> "**If a set of beliefs satisfy these axioms then they can be mapped onto probabilities** satisfying
> $P(\text{false})=0$, $P(\text{true})=1$, $0 \le P(x) \le 1$, and the rules of probability."

这是一座**桥**：左岸是信念度（**不是**概率），右岸是概率。**如果公理本身就是关于概率的，
桥的两头就是同一岸**，整个论证退化成「概率满足概率的规则」。

顺带丢掉的两样结构：

1. **Axiom 1 的 [Consequence] 是「先映射到实数」**，再由题注映射到 $[0,1]$。是**两步**，不是一步。
2. **Axiom 2 / 3 的形式是「存在一个函数」，不指定函数长什么样。** 你写成「具有相关性」/
   「条件概率的成立」：
   - 「相关性」太弱，而且在概率语境里 correlation 是另一个东西；原文是**函数依赖**（确定性的）。
   - 「条件概率的成立」直接把 $P(x,y)=P(x \mid y)P(y)$ 当成了公理 —— **而那恰恰是要被推出来的结论**
     （它写在题注里，不写在公理里）。

#### W2. Ex 2.2：结论对、论证有效，但用了一个你没写出来的前提

你写：「当然不是独立的，如果是的话，Figure 2.2 会是一张完全对称的图，比如 $P(a,b)=P(b,a)$」

独立的定义（式 2.11，书页 24）是 $P(x,y)=P(x)P(y)$，**它本身不蕴含对称性**。
要从独立推出 $P(x{=}a, y{=}b) = P(x{=}b, y{=}a)$，需要
$P(x{=}a)P(y{=}b) = P(x{=}b)P(y{=}a)$ 对所有 $a,b$ 成立 —— 这**只有在 $X$ 与 $Y$ 的边缘分布相同时**才对。

而这个前提**书上确实给了**，就在书页 23 Example 2.1：
"its two marginal distributions, $P(x)$ and $P(y)$, are **identical**"。

所以你的论证在**这一道题上**成立，但它借了 Example 2.1 的一个特殊性质，不是从独立的定义直接来的。
**这是第 1 章那条错题的同族形态**（`MISTAKES.md` 里「BSC 漏掉无记忆性」那条）：**用了却没列出来的假设**。
判据不变：写完一个论证，回头数一遍它用了几个前提。

两点补充：

- **反方向不能用**：对称 $\nRightarrow$ 独立。你用的是逆否（不对称 $\Rightarrow$ 不独立），逻辑没问题；
  但如果哪天图看起来对称，这个判据什么也说明不了。
- **作者的路子不需要那个前提**（书页 40）：若独立，则所有条件分布 $P(y \mid x)$ 都是同一个 $y$ 的函数、
  与 $x$ 无关；图 2.3a 每一行都不同，直接完事。**这条路对任意联合系综都成立。**

#### W3. Example 2.3 的结论「95% 准确率的检测，似乎也没啥用」—— 下得太快

数值全对（你的 0.161 vs 书页 25 式 (2.18) 的 0.16）✓，而且你是按刹车点自己先算的 ✓。
但**「没啥用」是错的**：检测把患病概率从 **1%** 提到 **16%**。

用几率（odds）看最干净：

$$\text{先验几率} = \frac{0.01}{0.99} = \frac{1}{99}, \qquad \text{似然比} = \frac{0.95}{0.05} = 19$$

$$\text{后验几率} = 19 \times \frac{1}{99} = \frac{19}{99} \approx 0.192 \;\Longrightarrow\; P = \frac{0.192}{1.192} \approx 0.161 \;✓$$

**检测提供的证据强度恒为 19 倍，与先验无关。** 显得「没用」的不是检测，是 1% 这个基础率太低 ——
19 倍乘上去也只到 16%。换个人群（比如先验 30%），同一个检测给出的后验是 89%。

**这正是 Ex 2.18（书页 36，你的第二档必做题）要证的东西**：

$$\log \frac{P(x{=}1 \mid y)}{P(x{=}0 \mid y)} = \log \frac{P(y \mid x{=}1)}{P(y \mid x{=}0)} + \log \frac{P(x{=}1)}{P(x{=}0)}$$

—— 证据项与先验项**可加且分离**。做到那题时回头看这一条。

还有一点：原文的落点是 "So in spite of the positive result, the probability that Jo has the disease is
**only 16%**"（书页 25）—— MacKay 说的是「只有 16%」，**没有评价检测有没有用**。「没啥用」是你加的。

**为什么值得单列**：base rate fallacy 有**两个方向**。街上那个人犯的是「95% 可靠 $\Rightarrow$ 95% 患病」；
而知道答案之后，很容易滑向反方向「才 16% $\Rightarrow$ 检测无用」。**两个方向的病根是同一个：
把似然比和后验概率混为一谈。** 你躲过了第一个，掉进了第二个。

#### W4. 笔误一处

「A 是 **Alphabetic** 的助记词」—— 原文是名词 **'alphabet'**（书页 22："The name $\mathcal{A}$ is
mnemonic for 'alphabet'."）。纯笔误，按快照规则可以就地订正。

---

### 三、术语正确性幻觉

#### T1. 「主观解释」+ 问题 4 的「智慧 / 生命」—— 两处叠加，指向同一个误解

核心概念里你写「概率的主观解释，或者说贝叶斯解释，即基于已有假设做推理时，相信某个命题成立的程度」
—— **这句本身是对的**（书页 26："It is also known as the subjective interpretation of probability,
**since the probabilities depend on assumptions**"）。

但问题 4 里你写：「频率解释更像是一个客观的描述，是脱离智能的客观存在的数学表示，
而推理是智慧（或者说生命？）本身的行为」。这一句把两件事绑上了：贝叶斯 $\leftrightarrow$ 智慧 / 主观，
频率 $\leftrightarrow$ 客观。**书恰恰在防这个绑定。**

- 你复述里没有的那道护栏（**书页 26**："The rules of probability ensure that **if two people make
  the same assumptions and receive the same data then they will draw identical conclusions**."）：
  **同样的假设 + 同样的数据 $\Rightarrow$ 同样的结论。**
  主观的是**假设的选择**；假设一旦定下，推理是**机械的、唯一的、可复现的**，一点「智慧」成分都没有。
- **"subjective" 在这里的全部含义就是 "the probabilities depend on assumptions"**，没有别的。
  它不是「因人而异」，不是「凭感觉」，更不是「需要智能」。

**还有一处**：原文的 big difference 那句是 **"Bayesians ALSO use probabilities to describe inferences"**
（书页 26 末 → 27 首）。**"also" 是关键字** —— 贝叶斯派不是**不用**频率解释，是在频率解释之外**还**用。
是**包含**，不是对立。原文前一段说得更明白："The man in the street is happy to use probabilities in
both these ways, but **some books on probability restrict** probabilities to refer only to frequencies"
—— **做限制的是频率派**。你抓到的关键词 "Inference" ✓ 是对的，但把两者的关系读成了对立。

**为什么危险**：这个误解在实际使用里会长成「贝叶斯不严谨 / 先验可以随便挑」。而本书后面
40 章全建在贝叶斯上（第 3、20-24、27-30、33、41 章），尤其第 28 章 *Occam's Razor* 的全部力量
恰恰来自「**不需要任何额外智慧，规则自己算出来的**」—— 把贝叶斯读成「智慧的行为」，那一章会完全无法接受。

---

### 四、你这一单元最值钱的地方（比上面所有批评都值钱）

#### P1. 问题 3 的「奇怪的概率理论」—— 方向完全正确，而且书上根本没写这一层

你写：

> 我们完全可以在 $P(\text{TRUE})=3.1415, P(\text{FALSE})=2.7183$，或 $P(x,y)=P(x\mid y)P(y)^2$ 的
> 数学表示下发展出一套（奇怪的）概率理论，这种奇怪的概率表示与前述通行的概率表示之间只差一个变换。

**这正是 Cox 定理的实质，而 Box 2.4 完全没有讲。** 公理只断言「**存在**函数 $f$、$g$」、不指定形式，
因此确实存在一整族「表示」，标准概率只是其中一个规范化的代表。你是从三条公理的**形式**
（存在性断言）读出这件事的 —— 这是本单元最好的一次主动推理。

**但你举的第二个例子经不起检验，而这个反例本身更有价值。** 我实算了一下：
$g(a,b)=ab^2$ **违反结合律**。$B(x,y,z)$ 有两种拆法，必须给出同一个数：

$$\text{拆法一：} \; g\big[B(x\mid y,z),\; g[B(y\mid z), B(z)]\big] = B(x\mid y,z)\cdot B(y\mid z)^2 \cdot B(z)^{4}$$

$$\text{拆法二：} \; g\big[g[B(x\mid y,z), B(y\mid z)],\; B(z)\big] = B(x\mid y,z)\cdot B(y\mid z)^2 \cdot B(z)^{2}$$

取 $B(x\mid y,z)=0.5,\ B(y\mid z)=0.4,\ B(z)=0.3$：拆法一 $=0.000648$，拆法二 $=0.00720$，
**比值恰为 $B(z)^2=0.09$**；而标准的 $g(a,b)=ab$ 两种拆法严格相等（数值验算见本文件末尾的复现命令）。

还有一个一行的代数论证：若存在单调的 $\varphi$ 使 $\varphi(uv)=\varphi(u)\varphi(v)^2$，
令 $u=1$ 得 $\varphi(v)=\varphi(1)\varphi(v)^2$，即对所有 $v$ 有 $\varphi(v)=0$ 或 $\varphi(v)=1/\varphi(1)$
—— 两者都是常数，与单调矛盾。**所以它连「差一个变换」都做不到。**

**而这个反例真正照出来的不是你，是 Box 2.4**：**结合律不在 MacKay 给的三条公理里**。
真正的 Cox 定理需要结合律（导出 $g$ 的函数方程）加上正则性（连续 / 可微），才能把 $f$、$g$ 的形式
钉到差一个重参数化。**Box 2.4 是简化陈述。** 你按书面的三条推出「可以有奇怪的表示」是**完全合规的**，
只是那三条不够强。

**结论**：$P(\text{TRUE})=3.1415$ 那类（单调重标度）站得住；$g(a,b)=ab^2$ 那类站不住。
差别在于前者是重参数化，后者改变了合取规则的**结构**。

#### P2. 「注意是公理 Axiom 不是定理 Theorem」—— 这个警觉对，我的预览措辞不准

你写「我仍然不喜欢你的表述，公理是理论体系的基石，是讨论的前提和出发点，不是仅仅为了『证』一个东西」。

**这个批评成立，我认。** 我在预览里问「Cox 公理**要证**的到底是什么命题」，措辞确实不准：
公理不证任何东西，是 **Cox (1946) 的定理**证明了「满足这三条的信念度可以映射成概率」，
公理是那个定理的**前提**。

但那个填空还是要还的，因为它没被答，而答案就是 Box 2.4 题注的第一句：

> 「如果一组信念度满足这三条公理，那么它们就可以 **被映射成概率**（并满足 $P(\text{false})=0$、
> $P(\text{true})=1$、$0\le P(x)\le 1$ 与概率的运算规则）。」

那样「不是概率的东西」就是 **degree of belief $B(\cdot)$** —— 正是 W1 那个替换要防的。

#### P3. 条件概率的边界条件你写全了

书页 23 式 (2.5) 下方的方括号原话是 "[If $P(y=b_j)=0$ then $P(x=a_i \mid y=b_j)$ is **undefined**.]"
—— 你写的是「无良好定义」，**没有**写成「等于 0」或「约定为 0」，是准确的。
这类边界条件最容易在复述里被磨平。

#### P4. 你抓到了 $\mathcal{H}$

「从这里开始作者强调了**假设** $\mathcal{H}$ 的重要性，每个公式里都加了个 $\mid\mathcal{H}$」✓
书页 24 括注原文 "($\mathcal{H}$ denotes assumptions on which the probabilities are based.)"。
这个观察在 2.2 节末尾兑现成 "you cannot do inference without making assumptions"
（**书页 26**，原文单独成行；你复述里没有这一句）—— **两处是同一件事**，你抓到了前一半。

---

### 五、两处对照

- **莎士比亚 / 培根那句算不算合法的概率陈述**：书页 26 的答案是「**算**，而且这正是贝叶斯观点」，
  同时明确告诉你 20 世纪统计学主流站在**反对**这一边。你复述里「与随机变量无关的 degree of belief」
  ✓ 已经站到了正确的位置 —— 原文正是 "degrees of belief in propositions that **do not involve
  random variables**"。**这一条在单元 B 变成了承重结构**，见单元 B 的 T1。
- **贝叶斯定理的形式**：式 (2.9)/(2.10) 两个形式你都写了 ✓，分母展开式
  $\sum_{y'}P(x\mid y')P(y')$ 也对 ✓。唯一少的是 $\mathcal{H}$ —— 书里从式 (2.6) 起每一条都带。
  （这一条也在单元 B 兑现了，见单元 B 的 A1。）

---

### 小结：进入单元 B 之前先做两件事

1. **把 Cox 公理重抄一遍，把每个 $P$ 换回 $B$**，并补上 Axiom 1 的 *[Consequence]*（先到实数）
   与 Axiom 2 / 3 的「**存在函数** $f$ / $g$」。
   这是本单元唯一一条**会往后污染**的错误 —— 2.3 节起整章都在做贝叶斯推断，而它的合法性执照就是这座桥。
2. **Ex 2.2 的论证补一行**：写明「因为两个边缘分布相同（书页 23）」。
   或者干脆换成书页 40 的路子（条件分布逐行不同），那条不需要额外前提。

三条已进 [`MISTAKES.md`](../../MISTAKES.md)：Cox 公理的 $B \to P$ 替换、Example 2.3 的反向 base rate、
Ex 2.2 的隐身前提（第 1 章同类错误的**第一次复发**）。

### 预览勘误（单元 A）

`PREVIEW.md` 单元 A 的对象清单第 4 条写「product rule 与 sum rule 每个都还有别名」——
**只有 product rule 有**（书页 24 "This rule is also known as the **chain rule**."）；
sum rule 原文只写 "a rewriting of the marginal probability definition"，没给别名。
按快照规则预览不回改，记在这里。

---

## 单元 B（2.3 节，书页 27-32）

### 主线：粒度换对了；漏洞只有一处，而它同时是你自己记下的两个问号的答案

这是三单元切法之后的第一份复述。**先说结果：粒度换对了。** 十一个坛子一个字没抄，
prior / likelihood / posterior / evidence 各就各位，似然原理落到了「哪些信息可以扔掉」上
—— 复述出来的是**论点**，不是例子。按旧切法（2.3 节前半单独成一个单元），你现在手上只会有一个坛子。

问题集中在一处，但它不小：你写下的这两句

> 「$f_H$ 只是一个参数，**不能当做随机变量**」
> 「$\mathcal{H}$……这个东西的必要性我还比较模糊」

与你在**同一段里**写下的先验 $P(\boldsymbol{\theta}\mid\mathcal{H})$ 是冲突的 ——
如果 $f_H$ 不能当随机变量，$P(f_H)$ 这个对象凭什么存在？答案是 2.2 节那座桥，
也正是「为什么这里依赖 2.2」的答案。见 T1。

---

### 一、你问的两处，先答

#### A1. $\mathcal{H}$ 到底包含什么，作者为什么每个式子都带着它

你的原话：「问题的设定难道不就是 $P(d\mid\theta)$ 这个公式本身么」。

**一半对，但方向反了。** 不是「$P(d\mid\theta)$ 就是 $\mathcal{H}$」，而是**先有 $\mathcal{H}$，
才写得出 $P(d\mid\theta)$**。书页 30 有一整段正面讲这件事，而你的复述里没有它：

> "We are assuming, for example, that the balls are drawn from an urn **independently**; but could
> there not be correlations in the sequence because Fred's ball-drawing action is not perfectly
> random? Indeed there could be, so **the likelihood function that we use depends on assumptions
> too**. In real data modelling problems, **priors are subjective and so are likelihoods**."

最后那句是本节的一条硬结论：**先验是主观的，似然也是主观的。** 后半句更容易被漏掉 ——
人们通常愿意承认先验是选的，却默认似然是「客观事实」。不是。

所以 $\mathcal{H}$ 至少打包三样，**每一样都是选择、都可能选错**：

1. **参数空间的形状**：$f_H$ 是一个 $[0,1]$ 里的数？还是每次投掷各有各的偏置？
2. **似然的函数形式**：各次投掷独立同分布 —— 这不是数学事实，是假设（上面那段就在拆它）
3. **先验** $P(\theta\mid\mathcal{H})$

写 $\mid\mathcal{H}$ 就是**把这三样选择留在式子表面、不让它们隐身**。这与第 1 章的错题
（BSC 漏掉无记忆性）和单元 A 的 W2（Ex 2.2 借了「两个边缘分布相同」）是同一件事的第三次出现：
**用了却没写出来的前提。** MacKay 的做法是把它做成记号纪律 —— 每个式子都带 $\mathcal{H}$，
你就没法假装自己没做选择。

还有一个更实的理由：你写「evidence 是归一化常数，很多时候可以忽略」，在**本章**成立；
但作者在书页 29 紧跟着补了一句 "However, in most data-modelling problems of any complexity,
**this quantity becomes important**"。$P(D\mid\mathcal{H})$ 带着 $\mathcal{H}$，是因为将来要拿它
**比较不同的 $\mathcal{H}$** —— 那时候它不再是常数，而是主角。现在不用管，但这就是它一路被带着走的原因。

#### A2. 问题 6：为什么第一次投掷两边一样，第二次就不一样了

你的原话：「不管 $f_H$ 是多少、如何分布，第一次和第二次投掷都是独立重复事件啊，为什么会有区别？」

**断点在「独立重复事件」这五个字**。准确的说法是：

$$x_1, x_2, \dots \text{ 在「给定 } f_H \text{」的条件下独立同分布，不是无条件独立同分布。}$$

书页 30 那段自己点了这件事，只是说得轻：「We are assuming, for example, that the balls are drawn
from an urn **independently**」—— 那个 independently 是**写在似然函数里面**的，
也就是**已经站在「参数取某个具体值」这个条件之下**。$f_H$ 未知时，这个条件不成立。

**一行式子就能看出来**：

$$P(x_1, x_2, \dots, x_N) = \int \mathrm{d}f_H\, P(f_H) \prod_{t=1}^{N} P(x_t \mid f_H)$$

**连乘号在积分号里面。** 只有当 $P(f_H)$ 是 $\delta$ 函数（也就是点猜测）时，积分才能穿过连乘号、
式子才真的分解成 $\prod_t P(x_t)$。先验只要有宽度，各次投掷就是**相关**的 ——
信息从 $x_1$ 经由 $f_H$ 流到了 $x_2$；点猜测把 $f_H$ 钉死，这条路被掐断，那里的投掷才是真独立。

**算出来差多少**（记先验均值 $\mu=1/2$、方差 $\sigma^2=\operatorname{Var}(f_H)$）：

| | 先验模型 | 点猜测 $f_H = 1/2$ |
| - | - | - |
| $P(x_1 = H)$ | $\mathbb{E}[f_H] = 1/2$ | $1/2$ |
| $P(x_1 = H,\, x_2 = H)$ | $\mathbb{E}[f_H^2] = \tfrac14 + \sigma^2$ | $\tfrac14$ |
| $P(x_2 = H \mid x_1 = H)$ | $\dfrac{\mathbb{E}[f_H^2]}{\mathbb{E}[f_H]} = \tfrac12 + 2\sigma^2$ | $1/2$ |
| $P(x_2 = H \mid x_1 = T)$ | $\tfrac12 - 2\sigma^2$ | $1/2$ |

第一行就是式 (2.33)：**它只用到先验的一阶矩**，所以只要均值是 $1/2$，第一次投掷两个模型必然一致。
第二次用到 $\mathbb{E}[f_H^2]$，也就是**二阶矩**，而方差正是「均值以外」的第一样东西，差值恰为 $2\sigma^2$。
一般地

$$P(x_{N+1} = H \mid x_1 \dots x_N) = \frac{\mathbb{E}\!\left[f_H^{\,n_H+1}(1-f_H)^{n_T}\right]}{\mathbb{E}\!\left[f_H^{\,n_H}(1-f_H)^{n_T}\right]}$$

第 $N{+}1$ 次预测要用到直到 $N{+}1$ 阶的矩。**这就是书页 31 那句 "depend on the whole prior
distribution, not just its mean" 的字面意思**：均值管第一次，方差管第二次，全部矩加起来就是整个分布。

**「$x_1$ 有什么特殊的」—— 它不特殊。** 单看任何一次投掷，边缘概率都是 $\mathbb{E}[f_H]=1/2$，
第 100 次也一样。$x_1$ 唯一的特殊之处是**它是唯一一个在没有任何数据时做出的预测**。
作者说的 "prediction for subsequent tosses" 指的是**条件预测** $P(x_2\mid x_1)$，不是边缘概率
$P(x_2)$ —— 按边缘读那句话是假的，两边都是 $1/2$。分歧只出现在条件概率和联合概率上。

**这就是「先验 $\neq$ 初始猜测」的实质。** 书页 31 那段顶上让你 "look back at example 2.6 (p.27)
and equation (2.31)"，那个回指是同一件事的数字版：

- 十一个坛子的先验均匀，$\sum_u f_u P(u) = \frac{1}{11}\sum_{u=0}^{10}\frac{u}{10} = 0.5$
  —— 没数据时，下一个球是黑的概率是 **0.5**；
- 观测到 10 次里 3 个黑之后，式 (2.31) 给的是 **0.333**。

如果先验真的只是「我猜 $f=0.5$」，这两个数会**都是 0.5**，观测到 3/10 也纹丝不动。
**点猜测的方差为零，学习率就是零。** 先验的宽度正是这个模型在第一步能被数据推动多远的量度
—— 差值 $2\sigma^2$ 里那个 $\sigma^2$ 就是它。二者恰好在第一次投掷上撞成同一个数，
只是因为第一次只用得上均值；这个巧合掩盖了它们根本不是同一种对象。

跨文献对照：这类「条件独立但不独立」的序列叫**可交换序列**（exchangeable），
de Finetti 定理说任何可交换的 0/1 序列都能写成 i.i.d. 伯努利的混合，就是上面那个
「连乘在积分里面」的式子。现代机器学习里 Bayesian model averaging 与 plug-in MLE 之差、
以及 Laplace 平滑为什么存在，都是这一条。

**具体数字不代算**：均匀先验下 $P(x_{N+1}{=}H \mid n_H, N)$ 等于多少，正是 Ex 2.8 的四问，
beta 积分（式 2.32）作者已经给了。上面是机制，不是答案。

---

### 二、错误

#### W1. evidence 的第二个名字是 marginal **likelihood**，不是 marginal evidence

书页 29 原文：「$P(n_B \mid N)$ is known as the **evidence** or the **marginal likelihood**.」

你写的是「evidence / marginal evidence」。错的恰好是那个带信息量的词：

$$P(D\mid\mathcal{H}) = \int \mathrm{d}\theta\, \underbrace{P(D\mid\theta,\mathcal{H})}_{\text{likelihood}}\, P(\theta\mid\mathcal{H})$$

它是**似然**对 $\theta$ 边缘化的结果，所以叫 marginal likelihood。写成 marginal evidence，
「marginal 是对谁做的」就失去了指向 —— 而你问题 2 答的「对参数 $\theta$ 边缘化」✓ 完全正确。
**这个名字本身就是那句答案的助记，丢了名字等于丢了助记。**

---

### 三、术语正确性幻觉

#### T1. 「$f_H$ 不能当做随机变量」与「$P(f_H)$ 是个概率分布」同时出现 —— 缺的正是 2.2 节

你在问题 5 写：

> 核心差异在于，$u$ 是一个随机变量，可以做重复实验，而 $f_H$ 只是一个参数，不能当做随机变量……
> 我不太理解你为什么说这里依赖 2.2 的东西。

**先看原文那段话是谁在说**（书页 30）：

> "**Given a restricted definition of probability that says 'probabilities are the frequencies of
> random variables'**, this example is different from the eleven-urns example. Whereas the urn $u$
> was a random variable, the bias $f_H$ of the coin **would not normally be called** a random
> variable. It is just a fixed but unknown parameter that we are interested in.
> **Yet don't the two examples 2.6 and 2.7 seem to have an essential similarity?**"

三处黑体指向同一件事：「$f_H$ 不是随机变量」只在**一个受限的定义之下**成立
（"Given a restricted definition…"）；"would not normally be **called**" 是**转述别人怎么叫**；
末句是**反问**。**这一整段是作者在提问，不是在给答案 —— 你把提问当成了答案。**

答案在 2.2 节，就是你上一个单元读的东西：概率是**信念度**，可以加在**任何命题**上，
包括不涉及随机变量的命题。书页 26 的原话是 "degrees of belief in propositions that
**do not involve random variables**"。$f_H$ 固定但未知，「$f_H$ 落在 $(f, f+\delta f)$ 内」
是一个我可以持有信念的命题，于是 $P(f_H)$ 合法。**这就是 essential similarity 的全部内容：
坛子与硬币在频率派眼里是两类问题，在信念度的定义下是同一类问题。**

**为什么算「用对词、想错事」而不是小瑕疵**：你在同一段里写下了先验 $P(\boldsymbol{\theta}\mid\mathcal{H})$，
并且正确地说它「与一个具体的猜测不同，是一个概率分布」✓ —— 这个对象只有在信念度的定义下才存在。
**「$f_H$ 不能当随机变量」与「$P(f_H)$ 是个概率分布」不能同时为真**，除非明确指出 $P$ 的含义
已经从频率换成了信念度。你用对了那个对象，但它的执照没写在你的复述里。

**马上兑现**：Ex 2.8 第一句就是 "Assuming a uniform prior on $f_H$, $P(f_H)=1$" ——
给一个固定但未知的物理常数指定一个密度函数。执照就是这一条。

单元 A 那条「与随机变量无关的 degree of belief」你当时写对了（见单元 A 第五节第一条），
**这一单元它从一句正确的复述变成了承重结构，而你没把两头接上。**

#### T2. 2.10 与 2.11 的答案相同，靠的不是似然函数相同，是**只差一个与 $\theta$ 无关的常数因子**

你问题 7 的答案：「似然和边缘概率的计算，都只与观测到的结果 $d_1$ 有关，对于生成模型的输出
不是 $d_1$ 的情况都可以完全忽略。」**这半句完全正确**，正是书页 32 的
"The details of the other possible outcomes and their probabilities are irrelevant."

但它答不了另一半 —— 为什么两个坛子的答案会一样。把两个似然摆出来：

| | $P(\text{黑}\mid A)$ | $P(\text{黑}\mid B)$ |
| - | - | - |
| Example 2.10 | $1/3$ | $2/3$ |
| Example 2.11 | $1/5$ | $2/5$ |

**这是两个不同的函数。** 按似然原理的字面表述（书页 32 灰框：all inferences and predictions
"should depend only on **the function** $P(d_1\mid\theta)$"），函数不同就该给出不同的推断
—— 可它们都给 $1/3$。

原因是这两个函数**成比例**（都差 $3/5$ 倍），而比例常数与 $\theta$ 无关，归一化时上下约掉：

$$P(A\mid d_1) = \frac{c\,P(d_1\mid A)P(A)}{c\,P(d_1\mid A)P(A) + c\,P(d_1\mid B)P(B)}$$

作者在灰框**前一句**把这层说了，关键词是 "varies with"：

> "We need only to know the likelihood, i.e., **how the probability of the data that happened
> varies with the hypothesis**."（书页 32）

「随假设怎么变」= **只看形状，不看整体倍数**。灰框是简写，前一句才是完整版 —— 而你复述的是灰框。

**这不是措辞讲究，Ex 2.8 立刻要用**：那题的似然是
$\binom{N}{n_H} f_H^{n_H}(1-f_H)^{N-n_H}$，算后验时 $\binom{N}{n_H}$ 直接丢掉。
**丢得掉的执照就是这一条。** 再远一点，MacKay 那句 "many classical statistical methods
violate it"，被违反的典型场景正是「换一个停止规则，组合系数变了，于是 p 值变了」
—— 而似然对 $\theta$ 的依赖一模一样。

---

### 四、遗漏

**查了，没有够格单列的。** 两处本来会写进这一栏的，都已经在别处出场，不重复计数：
「先验与似然都是主观的」（书页 30）是 A1 的核心证据；概率密度那条见下面小结第 2 点。

---

### 五、做得好的地方

- **P1. 把 generative model 提到第一位，并自己补出「为什么必须用概率表述」。**
  书页 27 只写 "Forward probability problems involve a generative model that describes a process
  that is assumed to give rise to some data"，**没有解释为什么是概率**。你补的那句
  （参数只决定数据的分布、而非确定性地决定数据本身）是原文没有的一层，且是对的。
- **P2. 「先验与一个具体的猜测不同，是一个概率分布」。** 书页 31 一整段的论点，你一句话收了 ✓。
  （问题 6 正是这句话的量化版 —— 你写对了这句，却没把它和问题 6 接上，见 A2。）
- **P3. 问题 3 答对了「likelihood 不是概率分布」的理由**：对 $\theta$ 求和 / 积分不为 1。
  书页 29 只下了结论 "The likelihood function is not a probability distribution"，**没给理由**，
  是你自己补的。
- **P4. MAP 在均匀先验下退化为 ML** —— 2.3 节没写，你从别处带过来，正确。
  第 1 章那条「见到 maximum likelihood 不去找先验假设」的错题，这里是它的**正面形态**。
- **P5. 问题 1 你说我的问法不对（「这不是什么分界线」）—— 我认。**
  书页 27 的结构就是 forward / inverse 两类问题**共用** generative model，
  区别只在算哪一侧的条件概率。我把它包装成「分界线划在哪」是多此一举。

---

### 小结：做 Ex 2.8 之前先看两条

1. **把 T1 那条执照补上**：在你的记号笔记里写一行 —— 「$P(f_H)$ 之所以合法，是因为 2.2 节把概率
   定义成信念度，而信念度可以加在不涉及随机变量的命题上（书页 26）」。这是本单元唯一一条
   **会往后污染**的错误：本书后 40 章都在给固定但未知的参数指定分布，执照只发这一次。
2. **概率密度不是离散概率**：书页 30 灰框你压成了「在区间上积分得到概率」，压掉的两条是
   **密度有量纲**（与 $v$ 的量纲互逆，离散概率无量纲）和 **"Don't be surprised to see probability
   densities greater than 1"**。Ex 2.8 要你画四张后验密度图 —— 先验 $P(f_H)=1$ 本身就是一个
   取值为 1 的密度，数据只会让它更尖，**画出来峰值超过 1 是正常的，不是算错了**。
3. **T2 的用法**：算后验时把与 $f_H$ 无关的因子（那个 $\binom{N}{n_H}$）直接丢掉，最后归一化。

两条已进 [`MISTAKES.md`](../../MISTAKES.md)：$f_H$ 的随机变量执照、似然原理的「只差常数因子」。

---

> **本文件数值验算的复现命令**（P1 的结合律反例）：
>
> ```bash
> uv run python -c "
> g = lambda a, b: a * b**2
> Bx_yz, By_z, Bz = 0.5, 0.4, 0.3
> left  = g(Bx_yz, g(By_z, Bz))
> right = g(g(Bx_yz, By_z), Bz)
> print(left, right, left/right, Bz**2)
> "
> ```

---

## 单元 C（2.4-2.7 节，书页 32-36）

### 主线：只有一个错，但它是本单元最贵的那一个 —— 而你自己做的两道题本来都能当场证伪它

这一单元的复述比前两个单元干净：核心概念基本扣在原文骨架上，问题 2 和问题 5 答得利落（P2、P3），
Ex 2.27 在本轮标着「决定不做」的情况下你不但做了，还比题目要求多推了一档（P4）。

漏洞只有一处，落在 **Jensen 不等式的取等条件**上：你写「$x$ 为均匀分布」，原文写「随机变量 $x$ 是常数」。

它值钱不在于「写错了一个条件」，而在于它**不是随手写错，是从两页之前的 (2.36) 串味过来的** ——
(2.36) 的取等条件确实是「均匀」。两条取等条件隔着两页，你把后一条的内容装进了前一条的名字里。
这正是本仓库最防的那一类（术语正确性幻觉）：词对、位置对、只有指向错了，
而且**在你唯一实际用到它的那道题（Ex 2.25）里，错的规则和对的规则给出同一个答案**，所以自查不出来。

预览里本来有两道闸能当场拦住它，两道都恰好被跳过：

- **问题 6 的后半**「回头看 Example 2.15，指出它用的是不等式本身还是取等条件」—— 没答；
- **Ex 2.26 的取等条件** —— 没写（那里取等给出的是 $P=Q$，跟「均匀」一点关系都没有）。

一个错误，两道本该抓住它的闸同时空转。下面 T1 详说。

---

### 一、我问的问题，有三处没答

#### Q1 后半：为什么信息量是 $\log\frac{1}{P}$ 而不是 $\frac{1}{P}$、也不是 $-P$

你只答了「$H$ 是 $h$ 的期望」。这半问是对的、也是干净的。

但预览这一问的重点在后半，**而且那后半是个预测靶子**：本节根本不给理由（书页 32 作者只说
*"In the next few chapters, we will establish that the Shannon information content $h(a_i)$ is
indeed a natural measure..."*），所以它要的不是复述，是**你现在先押一个理由，第 4 章回来验收**。
没押 = 靶子没立 = 第 4 章读到答案时你不会有任何被证伪或被证实的感觉。

**这一条建议现在补**（补在 `NOTES-*.md` 或 `EXERCISES.md` 里，**不要动 `RESTATE.md` 快照**）。
提示只给一条，跟预览里那条一样：两个独立事件同时发生，信息量该怎么合并？
把这个要求写成对函数 $h(\cdot)$ 的一个方程，剩下的形状基本就被逼出来了。

#### Q4 后半：不看书重算 Example 2.13 —— 这一问有具体后果，不是练手

你的 (2.43) 文字表述是对的、也确实做到了「不含公式的中文」这个要求，Ex 2.27 的代数更是全对。
但**你证的 (2.44) 只做了两组**（书页 34 原文也只写两组），而 **Example 2.13 是三组**
（数字 / 元音 / 辅音，各 $1/3$，组内分别 10、5、21 个等概率字符，书页 34）。
三组要么把 (2.44) 递归用两次，要么直接推广到 $m$ 组。

也就是说：这一问踩的正好是**你的证明覆盖范围之外的一步**。跳过它，你手上的可分解性就停在
「两组」上，而 Example 2.13 的答案 $\log 3+\frac13(\log 10+\log 5+\log 21)\simeq\log 30$
恰恰是它推广之后的样子。

#### Q6 后半：Example 2.15 用的是不等式本身还是取等条件

没答。**而这一问就是 T1 的解药**，见下。

---

### 二、错误

#### W1. (2.39) 的 **iff** 被写成了单向

你写：「当 $XY$ 独立时，$H(XY)=H(X)+H(y)$」。

原文（书页 33）：

> $H(X, Y ) = H(X) + H(Y )$ **iff** $P (x, y) = P (x)P (y)$.  (2.39)

而且 MacKay 在书页 33 特意注了一句 *"['iff' means 'if and only if']"* —— 他知道读者会滑过去。

**丢掉的是反向那一半，而反向才是干活的那一半**：可加性一旦成立，就能**反推出独立**。
正向只是个计算便利（独立时熵好算），反向是个判据（拿熵去判独立）。
这条反向以后会直接长成互信息 $I(X;Y)=H(X)+H(Y)-H(X,Y)$，以及「$I=0\iff$ 独立」。

#### W2. 「不动点」应为「驻点」（stationary point）

你写：「concave 函数在**不动点**一定取极大值，反之不成立」，下一句又用了一次「不是不动点」——
用了两次，所以不是笔误。

原文（书页 36）：

> If $f(\mathbf{x})$ is concave _ and there exists a point at which $\frac{\partial f}{\partial x_k}=0$ for all $k$,
> then $f(\mathbf{x})$ has its maximum value at that point.

**「梯度为零的点」在中文数学里叫驻点 / 稳定点 / 临界点；「不动点」(fixed point) 专指 $f(x)=x$ 的点，
是完全另一个概念。**

后果不是措辞问题，照字面执行会指到错的点。取 $f(x)=-x^2+10$（concave）：

- **驻点** $x=0$，$f(0)=10$ —— 极大值，判据成立 ✓
- **不动点** 解 $-x^2+10=x$ 得 $x=\frac{-1+\sqrt{41}}{2}\approx 2.70$，$f\approx 2.70$ —— 离极大值差着十万八千里 ✗

后半句「反之不成立（偏导数可能无定义或极大值在边界上）」内容是对的，
对应书页 36 的两个反例：$f(x)=-|x|$ 在 $x=0$ 处导数无定义；$f(p)=\log p$ 在 $p\in(0,1)$ 上
最大值在边界 $p=1$ 取到、那里梯度是 1 不是 0。

---

### 三、术语正确性幻觉

#### T1. Jensen 的取等条件 —— 你装的是 (2.36) 的内容

你写（核心概念 + 问题 6，两处一致）：

> Jensen 不等式: 对于 convex 函数，$E(f(x))\geq f(E(x))$ **iff $x$ 为均匀分布**时取等号
> …… 取等号意味着随机变量 $x$ 的概率分布是均匀分布

原文（书页 35，MacKay 在书页 44 又原样重述了一遍，可见他知道这里容易翻车）：

> If $f$ is **strictly** convex ^ and $E[f(x)] = f(E[x])$, then **the random variable $x$ is a constant**
> (with probability 1).

两处不同，都要紧：

1. **「常数」不是「均匀分布」**。常数是分布退化到一个点（最不均匀的那种）；
   均匀分布是分布铺平（在有限字母表上最不像常数的那种）。**你把两者写反了。**
2. **漏了 strictly。** 非严格凸时这个推论根本不成立：取 $f(x)=x$（既凸又凹但不严格），
   $E[f(x)]=f(E[x])$ 对**任何**随机变量都成立，推不出任何东西。
   MacKay 在书页 35 单独定义 strictly convex（*"the equality holds only for $\lambda=0$ and $\lambda=1$"*）
   就是为了给这句话做前提，而 strictly 这个定义在你的核心概念里也没有。

**串味的来源看得很清楚。** 隔两页的 (2.36)（书页 33）：

> $H(X)\le \log(|\mathcal{A}_X|)$ with equality **iff $p_i = 1/|\mathcal{A}_X|$ for all i**.

那条的取等条件确实是均匀。你把它搬到了 Jensen 名下。

**三条独立的证伪，其中两条就在你自己这一轮的作业里：**

| 证伪 | 在哪 | 怎么证伪 |
| - | - | - |
| **Example 2.15** | 书页 35（预览的问题 6 后半点名要你回看的就是它） | 那里的 $P$ 恰好**就是均匀的** $(1/3,1/3,1/3)$。按你的规则，取等自动成立，于是「三个正方形」这道题对**任意**三个正方形都无话可说 —— 题目变成空的。而 MacKay 是**反过来用**的：由取等推出 $x$ 是常数，故三条边必须相等，最大的正方形面积就是 $100\,\mathrm{m}^2$。**整道题的全部内容就是那个取等条件，而你的版本让它归零。** |
| **你的 Ex 2.26** | 你自己写的，只差最后一行 | 那里喂进 Jensen 的随机变量是 $u=Q(x)/P(x)$，取等条件是 $u$ 恒定，翻译出来是 $P=Q$ —— **跟均匀分布毫无关系**。你没写这一行，所以这条证伪没触发（见 `EXERCISES.md` 该题判卷） |
| **你的 Ex 2.25** | 你自己写的，而且写对了 | 你写的是「等号成立的条件是 **$y$ 为恒定值**」—— 对的，$y=1/P(x)$ 恒定。而「$P$ 均匀」是这个特例的**结论**，不是 Jensen 的条件。你在题里用对了、在复述里的一般规则却是错的 |

**正确的一句话是：取等条件永远说的是「你喂进 Jensen 的那个随机变量是常数」；
它翻译成什么，取决于你喂的是谁。** 喂 $1/P(x)$ 得到「$P$ 均匀」，喂 $Q/P$ 得到「$P=Q$」，
喂边长得到「三边相等」。三次同一个条件，三个完全不同的结论 —— 记成「均匀分布」就只剩第一个。

**附带一条轻的**：你写「对 $x$ 要求什么 —— $x$ 是一个随机变量」。真正的要求还有一条没写：
**$x$ 的取值要落在 $f$ 凸的那个区间内**（书页 35 的定义是 "convex ^ over $(a,b)$"）。
$\log(1/x)$ 只在 $x>0$ 上凸，你在 Ex 2.26 里用的 $u=Q/P\ge0$ 正好满足，用对了但没说。

已入 [`MISTAKES.md`](../../MISTAKES.md)。

---

### 四、做得好的地方

#### P1. Ex 2.25 的裸试踩中了 MacKay 亲自预告的那个坑 —— 逐字同一个

这是本轮最值钱的一条记录，详见 `EXERCISES.md` 该题判卷。摘要：MacKay 在书页 44 写
*"We could define $f(u)=\log\frac1u$ ... and think of $H(X)=\sum p_i\log\frac{1}{p_i}$ as the mean of $f(u)$
where $u=P(x)$, but this would not get us there – it would give us an inequality in the wrong direction."*
你的裸试是**同一个函数、同一个随机变量、同一个反方向**，而书页 37 的题干 hint
（*"you have quite a lot of freedom in choosing these"*）正是为这一步准备的。

**「裸试」这个设计第一次拿到硬证据**：它记下的不是随便一次失败，是作者预判到、并专门写了 hint 的那次。

#### P2. 问题 2 答得极准

「因为 $h$ 高的概率低，在期望中权重低」—— 一句话，把 $h$ 与 $H$ 的闸关死了。
表 2.9 里 j 的 $h=10.7$ 但 $p=0.0006$，空格的 $h=2.4$ 但 $p=0.1928$：
$H$ 是按 $p$ 加权，不是按 $h$ 的取值范围居中。这一问以后不会再错。

#### P3. 问题 5 的两个零概率边界是你自己推的，正文没讲

书页 34 的 2.6 节只给了 (2.45) 的定义和「不对称」这两句，**$Q(x)=0$ 而 $P(x)>0$ 会发散、
反过来贡献为 0**，原文一个字没写。你两个方向都答对了 —— 后一条要用 2.4 节
$0\times\log(1/0)\equiv 0$ 那条约定（书页 32），前一条要看出 $\log\frac{P}{0}$ 发散。
把隔了两节的两个零件接上了。

#### P4. Ex 2.27 你在「决定不做」的标记下做了，而且多做了一档

代数我逐行验过，(2.43) 和 (2.44) 全对。题目原话只要求 "Prove that the entropy is indeed
decomposable as described in equations (2.43–2.44)"（书页 37），你把两分的一般式独立又推了一遍。
细节见 `EXERCISES.md` 该题判卷。

---

### 五、笔误清单（这几处可以直接改 `RESTATE.md`，属「写错的字」不属「想错的事」）

| 位置 | 现在 | 应为 |
| - | - | - |
| joint entropy 那条 | $H(XY)=H(X)+H(y)$ | $H(Y)$（小写 $y$） |
| entropy 那条 | 「iif」 | 「iff」（书页 33 原文专门注了 *"'iff' means 'if and only if'"*） |
| entropy 那条 | 「平均分布」 | 「均匀分布」（uniform） |
| 全节 | $\mathcal{A}_x$ | $\mathcal{A}_X$（下标是系综名，大写；全书体例） |

**W1、W2、T1 不要回去改** —— 那三条是「想错的事」，正式去处是本文件与 `MISTAKES.md`。

---

### 六、预览勘误（单元 C）—— 问题 3 我自己剧透了

预览的问题 3 后半要求「把 2.4-2.6 里所有『只陈述不证明』的结果列出来，标出哪几条是你的习题」，
**而同一份预览的「只陈述不证明」那个引用块里已经把答案写全了**：

> 2.4-2.6 一共抛出四条结果而不给证明：$H\ge0$ 的取等条件、(2.36)、(2.39)、(2.46)。
> 其中 (2.36) 是 Ex 2.25、(2.46) 是 Ex 2.26……

问的和答的隔了不到一屏。你只答了「待证明，证明需要依赖 Jensen 不等式」（这半问是对的），
**后半没答不算你的账，是我把靶子和答案印在同一张纸上了。**

教训进下一单元的预览：**凡是问题段要考的东西，正文段就不能给完**。
刹车点表可以说「这里有一条只陈述不证明的性质」，但不能替他把四条列全。
