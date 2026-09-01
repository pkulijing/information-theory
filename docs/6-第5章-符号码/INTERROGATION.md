# 第 5 章 拷问（第 3 步）

> **AI 产物，对照原文批改 `RESTATE.md`。** 三类逐一检查：遗漏 / 错误 / 术语正确性幻觉。
> 每条给出书页作为证据。
>
> **`RESTATE.md` 是快照，本文件里的任何一条都不要回去改进那份复述** —— 概念性错误的去处是
> 这里与根目录 `MISTAKES.md`。只有笔误（写错的字、公式打错）才回去订正，本文件末尾单列。

---

## 单元 A（书页 90-97）

**2 条发现，都在「错误」栏；「遗漏」栏与「术语正确性幻觉」栏为空。**

### A1（错误）—— 橡胶手套里的水，对应的就是 Kraft 不等式的左边

**你写的**（Q2 末段）：

> 我并不认为水的总体积在这里有一个完全对等的对应，手套里的水是不可压缩的，但数据是可以压缩的。

**原文**（书页 90，`About Chapter 5`）：

> "Imagine a rubber glove filled with water. If we compress two fingers of the glove, some other
> part of the glove has to expand, because the total volume of water is constant. (Water is
> essentially incompressible.) Similarly, when we shorten the codewords for some outcomes, there
> must be other codewords that get longer, if the scheme is not lossy. **In this chapter we will
> discover the information-theoretic equivalent of water volume.**"

**问题出在「被压缩的是什么」这一步错位了。**

比喻里被捏扁的是**手套的手指**，不是水。作者自己把对应关系写死在同一句里：
"when we **shorten the codewords**" ←→ "if we **compress two fingers of the glove**"。
所以：

| 比喻 | 码的世界 |
| - | - |
| 捏扁两根手指 | 缩短某几个码字 |
| 别处必然鼓起来 | 别的码字必须变长 |
| **水的总体积恒定** | $\sum_i 2^{-l_i}$ 这个总量 —— **就是 Kraft 不等式的左边** |

**数据压缩不是靠压缩「水」实现的，是靠把水挪到该去的地方** —— 把便宜（长）的码字给低概率符号、
贵（短）的码字给高概率符号。总预算一分没变，压缩率却变了。这正好是单元 B（§5.3-§5.4）
整节要做的事：把概率放回来之后，这份固定预算该怎么分。

**你的直觉里有一半是对的，但对的不是那一半。** 比喻确实有一处不严丝合缝，只是不在
「可不可压缩」上，而在**「恒定」这个词上**：Kraft 是 $\le 1$ 而不是 $=1$。装满水的手套对应的
是**完备码**（取等）；不完备的码（比如书页 93 页边点名的 $C_1=\{0,101\}$，$\sum 2^{-l_i}=5/8$）
对应的是**没装满的手套** —— 预算没花完，白白浪费。你要挑这个比喻的毛病，该挑的是这里。

**为什么这条排在第一位**：`PREVIEW.md` 单元 A 那一节写的是「这一单元要交付的，就是那个『水的总体积』
到底是什么」。Kraft 不等式的式子你写对了、约束对象是码长你也答对了，但**没把这个式子和作者
埋的那条线接上** —— 也就是说，本单元的中心结论你拿到了零件，没拿到那句话。

---

### A2（错误）—— 「只考虑前缀码就够了」需要两个方向合起来，只有 Kraft 那一半不够

**你写的**（Q3 末两行）：

> 二者并不是严格的逆命题，McMillan 证明的方向上并不涉及 prefix code。**Kraft 证明的方向支撑了
> 我们只考虑前缀码的选择。**

**前半句是对的，而且比原文更准确** —— 作者在书页 95 用了 "converse" 这个词，但你指出这两条严格
说并不互为逆命题（Kraft：不等式 ⇒ 存在前缀码；McMillan：唯一可译 ⇒ 不等式），这个观察成立。

**后半句错了，而且错的方式正好是你上一句提醒过自己的那件事。**

「只考虑前缀码不损失性能」这句话的完整论证是**两步接力**，缺一步就断：

1. 拿到任意一个唯一可译码 $C$，它的码长 $\{l_i\}$ 满足 $\sum_i 2^{-l_i}\le 1$ —— **这一步是 McMillan**
2. 既然这组码长满足 Kraft 不等式，就存在一个**前缀码**具有同一组码长 —— **这一步是 Kraft**
3. 两个码码长相同 ⇒ 期望长度 $L(C,X)=\sum_i p_il_i$ 相同 ⇒ 换成前缀码没有任何损失

**去掉第 1 步会垮成什么样**：单靠 Kraft 那一步，你只知道「满足不等式的码长有前缀码可用」，
但**完全不知道唯一可译码的码长是否满足那个不等式**。逻辑上还留着一个口子：某个唯一可译码
的码长比任何前缀码都短（即 $\sum 2^{-l_i}>1$），那它就打败了所有前缀码，限定只用前缀码就
真的会损失性能。**McMillan 那一半的全部作用，就是把这个口子堵死。**

**同一个缺口，在同一天露了两次头。** 书页 94 §5.2 开头作者连问两次「最多能有几个码字」，
第二问（码里含一个长度 1 的码字 `0`、其余长度 3 时）你答「对于 prefix code 显然是 4 个……
对于非 prefix code，我想不到一个完整的证明」。堵住那个口子的工具正是 McMillan 方向：
预算 $1-1/2=1/2$，每个长度 3 的码字花 $1/8$，故**任何唯一可译码**最多 4 个，不限于前缀码。
作者在同一处也只给了直觉 —— *"Intuitively, we think this unlikely."*（书页 94），证明留到下一页。

原文对应（书页 95）：

> "We want codes that are uniquely decodeable; prefix codes are uniquely decodeable, and are easy
> to decode. So life would be simpler for us if we could restrict attention to prefix codes.
> **Fortunately, for any source there is an optimal symbol code that is also a prefix code.**"

那个 "Fortunately" 一句所断言的东西，就是上面三步的合成。

---

### Q1 / Q4 / Q5：全对，不列条目

**Q1**：

| 你的断言 | 证据 |
| - | - |
| 前缀码 ⇒ 唯一可译 | 书页 92："A prefix code is uniquely decodeable." |
| 唯一可译 ⇏ 前缀码 | 书页 93-94：$C_6$ 不是前缀码但唯一可译 |
| 前缀码与完备码无子集关系 | 两个方向都有实例：$C_6$ 完备但非前缀（书页 93-94）；$C_1$ 是前缀码但不完备（书页 93 页边："$C_1$ is an incomplete code."） |
| 完备码 ⇒ 唯一可译 | 书页 95 的定义里就写着「uniquely decodeable」，成立 |

**Q4** —— 你指认的步骤准确无误。书页 95 原文：

> "Now assume $C$ is uniquely decodeable, so that for all $x\ne y$, $c^+(x)\ne c^+(y)$.
> Concentrate on the $x$ that have encoded length $l$. There are a total of $2^l$ distinct bit
> strings of length $l$, so it must be the case that $A_l\le 2^l$."

「唯一可译是 $A_l\le 2^l$ 的原因」——就是这一句，一个字不差。

**Q5** —— 也对。$S=1$ 是指数行为的分界，$S>1$ 时 $S^N$ 终将超过 $l_{\max}N$ 这个一次多项式，
与 "$S^N\le l_{\max}N$ 对所有 $N$ 成立" 矛盾；$S\le 1$ 时不矛盾。所以证明能且只能排除 $S>1$，
给出的界就是 1。

---

### 「遗漏」栏为空

`RESTATE.md` 是压缩，不是默写，这一栏空是正常结果。

两条前瞻线索（前缀码与二叉树的对应、codeword supermarket 图）不属于遗漏，
已转存到单元 B 的预览 —— 它们在 Huffman 那里才承重。

---
