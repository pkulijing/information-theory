# 第 4 章 拷问记录

> **第 3 步产物，AI 撰写。** 按「错误 / 术语正确性幻觉 / 遗漏」组织，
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

## 单元 A（`About Chapter 4` + §4.1 + §4.2，书页 66-74）

### 结论：本单元无够格的发现

三类都查过。**错误、术语幻觉、遗漏三栏均为空。**

六个问题里 1、2、5、6 干净；3 与 4 我一度判为有问题，逐条核回原文后都不成立，
原因与判据一并记在下面 —— 记的不是「我改了」，是**这两条为什么过不了门槛**，
它决定了后面几个单元的拷问该怎么下手。

#### 曾判「$H_0(X)$ 不是无损压缩的下界」—— 不成立，是我读窄了

「关键概念」原话是「$H_0(X)$ …… 也是对这个 ensemble 的输出做无损压缩所需的最少的 bit 数」。
这句话有两种读法：

| 读法 | 内容 | 对不对 |
| - | - | - |
| A | 无损压缩的**平均**码长下界 | 错，平均码长下界是 $H(X)$ |
| B | 要对**任意**结果都保证无损，所需码长的下界 | **对，这就是 Ex 4.5 的结论** |

我按 A 判了，而复述取的是 B —— 紧挨着的前半句写着「完整区分一个 ensemble 的**所有结果**所需的
最少的二进制 bit 数量」，「所有结果」已经把读法定死了。

**B 是作者本人的口径。** Ex 4.5 解答（书页 86）：

> "you can't give $|A_X|$ outcomes unique binary names of some length $l$ **shorter than** $\log_2|A_X|$ bits,
> because there are only $2^l$ such binary names, and $l<\log_2|A_X|$ implies $2^l<|A_X|$, so at least two
> different inputs to the compressor would compress to the same output file."

同一份 `EXERCISES.md` 里 Ex 4.5 的解答用的正是这个论证，与作者逐句同构。

**连带撤销**：Q3「63 挂的是 $H_0(X)$，是表达信息所需的最小的 bit 数」我曾判为「对象错」。
书页 72 的原话是 *"the **size of a file** that encodes the outcomes"*，而「表达信息所需的最小 bit 数」
就是文件大小的另一种说法；在 64 个等概率结果的例子里它确实等于 $H_0$。**答案本身没问题。**

#### 曾判「$H_2(p)$ 认成 cross-entropy loss」—— 不成立

复述原话是「很眼熟：cross-entropy loss」。「很眼熟」说的是式子形状像，而形状确实像。
我在那条发现里自己写了「如果你的意思是式子形状像，那没问题」—— **一条要靠对方选错读法才成立的发现，
本来就不该报**。这正是 `CLAUDE.md` 里「拿『与原文不同』当标准，而不是拿『对读的人有害』当标准」那条禁令。

#### 曾判「Q4 只解释了一半」—— 不成立

Q4 答的是「每个五字母词概率相等 + 首字母 a-z 概率不同」。我判它没解释「为什么总和仍是 15 bit」。
但这两个前提**已经蕴含**了补偿：词等概率 ⇒ 每词恒 15 bit，首字母不等概率 ⇒ 首位 $h$ 有差异，
两者同时成立时后续字符必须补偿，这是推论不是另一个前提。书页 73 那个 `so` 从句
（*"so the letters that follow an initial `z` have lower average information content per character"*）
是把推论写出来，不是补一个缺失的环节。

### 答得好的地方（将来重考时别一起否掉）

1. **Q1 全对，下界算法用对了**：$\log_2 24=4.585$ bit ÷ 每次称量 $\log_2 3=1.585$ bit $=2.9$ → 3 次。
   顺带答出「若用二值测量要 5 次」，这个对照书上没直接给，是自己补的
2. **Q2 抓住了塌缩的机制**。走的是概率连乘 $\frac{63}{64}\cdot\frac{62}{63}\cdots\frac{n}{n+1}\cdot\frac1n=\frac1{64}$，
   书页 72 式 (4.14) 走的是信息量连加。两条路等价（$\log$ 把乘法变加法），望远镜式相消这个要点抓到了
3. **Q5 用「加不加概率权重」一句话说清了 $H_0$ 与 $H$ 的差别**，与书页 74 的
   *"does not include any probabilistic element"* 是同一个意思，取等条件（均匀分布）也给对了
4. **Q6 两条路都复述准确**，有损那条自己举了图像压缩的例子
5. **Ex 4.1 解答第 1 条那句观察**：「虽然不平衡的概率是百分之百，但我们观测到的事件 A 更重仍然是有信息量的，
   二者并不等价」—— 它与书页 68 判 6 对 6 次优所用的 *"these two sets of balls can never balance"* 是同一个事实

### 这一单元真正的缺口在 `EXERCISES.md`，不在 `RESTATE.md`

复述本身没有可指认的错误。Ex 4.1 的判卷里有一条实打实的：**作者的五个小问里凡是问「多少 bit」的
（(b)、(c) 后半、(d)、(e)）都没算**，而那是这五问的全部用意。已记入
[`MISTAKES.md`](../../MISTAKES.md) 第 4 章。


---

## 单元 B（§4.3 + §4.4 + §4.6，书页 74-81、83-84）

### 结论：2 条，都在「条件」与「半程」上，不在理解上

关键概念七条逐条核过原文，**全部准确**，其中定理陈述带对了量词。六个问题里 1、3、4、5 干净，
2 与 6 各缺一环。遗漏栏为空。

### 先认一条：Q4 的「两点区别」是我出错了

你写「第二个区别我不知道是什么意思」—— **不是你漏了，是那一点被我自己在 Q6 的题面里预先说掉了。**

我出 Q4 时想的两点是：① 典型集不含最可能的元素（书页 80 那个括号）；
② $S_\delta$ 才是分块压缩的最优子集、典型集不是（书页 84）。而 Q6 的题面第一句写的正是
「分块压缩的最优子集按定义就是 $S_\delta$，不是典型集」—— ② 已经在那里交给你了，
你当然不会再把它当成 Q4 的答案。

**所以 Q4 事实上只有一点可答，而你答出来了。** 加上「建立在哪个量上」也答对（见下），
**这一问满分。**

这是本章第二次出题失误（第一次是单元 A 的 Q6 第二问）。两次都是同一个动作：
**把答案写进了另一处的题面或正文**。这正是 issue #4 记的那个病，只是它记的是「正文段泄露问题段」，
而这两次是**问题段之间互相泄露**。收尾时把这个新形态补进那条 issue。

### B1 `[适用条件]` Q2 漏掉了作者用括号补的那个条件，导致断言有反例

你的答案：

> $H_{\delta}(X)\leq H_0(X)$，当且仅当 $\delta=0$ 时等号成立

不等式对。**取等条件不对** —— 书页 75 原文把条件写在括号里：

> "Note that $H_0(X)$ is the special case of $H_\delta(X)$ with $\delta = 0$ **(if $P(x)>0$ for all $x\in\mathcal{A}_X$)**."

**反例**：取 $\mathcal{A}_X=\{a,b,c\}$、$P_X=\{0.5,\,0.5,\,0\}$。

- $H_0(X)=\log_2|\mathcal{A}_X|=\log_2 3\approx1.585$
- $S_{\delta=0}$ 是最小的满足 $P(x\in S)\ge1$ 的子集 $=\{a,b\}$，于是 $H_{\delta=0}(X)=\log_2 2=1$

$\delta=0$，但 $1\ne1.585$，**不取等**。零概率的 $c$ 计进了 $|\mathcal{A}_X|$，却进不了 $S_0$。

**为什么这条值得单列**：Q2 问的就是「在什么条件下这个关系成立」，而你答的是「什么时候取等」——
这两问不是一回事。$H_0$ 与 $H_\delta$ 是**两套不同的计数口径**：前者数字母表，后者数子集。
它们只在字母表里没有死元素时对得上。

### B2 `[半程]` Q6 答到了「典型集可数」，但没答「数它是为了数谁」

你的答案：

> 因为典型级的元素数量可以估算：$2^{NH}$

对，但停在半路。**问题是「引入典型集是为了什么」，答「因为它能数」还差一环** —— 数它自己有什么用？
书页 84 的链条是三环：

> "The answer is, **we can count the typical set**. We know that all its elements have 'almost identical'
> probability ($2^{-NH}$), and we know the whole set has probability almost 1, so the typical set must have
> roughly $2^{NH}$ elements. Without the help of the typical set (**which is very similar to $S_\delta$**)
> **it would have been hard to count how many elements there are in $S_\delta$**."

① 典型集可数 → ② 它与 $S_\delta$ 很相似 → ③ 所以 $S_\delta$ 也数得清。你给了 ①，缺 ② 与 ③。

**② 是最容易被自己的 Q4 答案挡掉的一环**：你在 Q4 里强调的是两者的**区别**（$S_\delta$ 含最可能元素、
典型集不含），而书页 84 强调的是两者**很相似**。这两句话都对，但只记住前一句，
就看不出「绕道典型集」为什么划算 —— 绕道的全部理由正是它跟目标很像、又比目标好数。

### 遗漏：本单元为空

按门槛查过，唯一的候选是 §4.6 那句收口（书页 83：*"regardless of our specific allowance for error,
the number of bits per symbol needed to specify $x$ is $H$ bits; no more and no less"*）没进复述。
挡下的理由：**你在「关键概念」里陈述 Theorem 4.1 时把量词带全了**（「对于任意 $0<\delta<1$ 和任意
$\epsilon>0$」），「与 $\delta$ 无关」这层已经在你手上；Q3 没展开是因为我问的是「发生了什么」，
你答「趋近于 $H$」，字面上已经答了。**理由只剩「原文写了」，不报。**

### 答得好的地方（将来重考时别一起否掉）

1. **Q1 连作者的那个方括号都复述到了**。你写「这样得到的是 $S_\delta$ 的一个可能结果，
   并不是说 $S_\delta$ 一定是这样得到的（充分而不必要）」—— 书页 75 的方括号正是这句：
   *"In ensembles in which several elements have the same probability, there may be several smallest
   subsets that contain different elements, but all that matters is their sizes (which are equal)."*
2. **Q4 的「建立在哪个量上」答对了，而且答的就是原文**。我在题面里写「不是概率排序」，
   想引到 $\frac1N\log_2\frac1{P(x)}$ 上；你答「建立在 $2^{-NH}$ 这个概率值上」—— 书页 80 的原话正是
   *"We define the typical elements of $\mathcal{A}_X^N$ to be those elements that have **probability close to
   $2^{-NH}$**"*。两种说法是同一件事的两面，你写的定义式也完全正确。
3. **Q5 全对，而且比作者写得干净**。你的链条：定义取绝对值 → $2^{-N(H+\beta)}<P(x)<2^{-N(H-\beta)}$
   → 比值可达 $2^{2N\beta}$ → 代 $\beta=\alpha/\sqrt N$ 得 $\log_2 r\propto\sqrt N$。
   与书页 83 的 *"their values of $\log_2\frac1{P(x)}$ are within $2N\beta$ of each other"* 逐项对上。
   作者最后写成 $2^{\alpha\sqrt N}$，把因子 2 吸进了 $\alpha$；**你把 $2N\beta$ 显式留着，更清楚**。
4. **Theorem 4.1 的陈述带对了量词**，并自己补了极限形式 $\lim_{N\to\infty}\frac1N H_\delta(X^N)=H$。
   补得对：对每个固定的 $\delta$，定理里那句「存在 $N_0$ 使 $N>N_0$ 时……」就是极限的定义。
5. **$\delta$ 的定性说明准确**：「其实就是有损压缩的『损』」——
   书页 75 的 *"δ is the probability that there will be no name for an outcome x"*。

### 一条定位（不是发现）

你在 Q5 末尾写「这个比值应该来自 4.5 的证明，我这轮并没有读」。

**那个界没藏在 §4.5 里，书页 83 的 §4.6 正文就把它复述了一遍**：
*"if we are to keep our bound on the mass of the typical set, $P(x\in T_{N\beta})\ge1-\frac{\sigma^2}{\beta^2 N}$,
constant?"* —— 它的**推导**在 §4.5（你绕过去了），但**式子本身**在你读过的那一页上。
你没有靠没读过的东西作答。
