# NOTES：odds、log odds 与似然比

> **记号 / 前置数学笔记，供跨章回查。** 起因是第 3 章 §3.4 的判卷里用到了「把贝叶斯定理写成 odds 形式」，
> 而中文里没有一个好用的词 —— 见下面第 0 节。

## 0. 先说名字：不要叫它「几率」

**中文里「几率」就是「概率」的同义词**（辞书义、日常义都是），拿它去译 odds 会让
「概率与几率单调对应」这句话读起来像废话或胡话。本仓库此后一律：

| 英文 | 本仓库写法 | 说明 |
| --- | --- | --- |
| probability | 概率 $p$ | |
| **odds** | **odds** $O=\dfrac{p}{1-p}$ | 直接用英文。中文医学统计里译「优势」（优势比 = odds ratio），赌博语境译「赔率」，都不够通用 |
| log odds / logit | **log odds** $a=\ln\dfrac{p}{1-p}$ | MacKay 书页 264 式 (18.16) 用的就是 "log odds" |
| likelihood ratio | 似然比 | |

**MacKay 自己的说法**：Ex 2.18 / 2.19 里叫 **"posterior probability ratio"**（后验概率比）；
书页 264 (18.16) 叫 **"log odds"**，并说它「also been called the **weight of evidence** in favour of $H_1$」；
书页 53 用 "The odds may be hundreds to one against it" 这种日常说法。

## 1. 定义

对一个概率为 $p$ 的命题（$0<p<1$）：

$$O \;=\; \frac{p}{1-p} \;=\; \frac{\text{它成立的概率}}{\text{它不成立的概率}}$$

赛马「三比一」说的就是 $O=3$，对应 $p=3/4$。反解：

$$p=\frac{O}{1+O}$$

**$p\in(0,1)$ 与 $O\in(0,\infty)$ 是一一对应的。** $p=1/2\leftrightarrow O=1$。

## 2. 「概率与 odds 严格单调对应」的三个证明

**证法一（直接求导）**：$O(p)=\dfrac{p}{1-p}=\dfrac{1}{1-p}-1$，

$$O'(p)=\frac{1}{(1-p)^2}>0\quad\text{对一切 }p\in(0,1)$$

严格递增。反方向 $p(O)=\dfrac{O}{1+O}$，$p'(O)=\dfrac{1}{(1+O)^2}>0$，也严格递增。

**证法二（不用微积分）**：设 $0<p_1<p_2<1$，则

$$\frac{p_2}{1-p_2}-\frac{p_1}{1-p_1}=\frac{p_2(1-p_1)-p_1(1-p_2)}{(1-p_1)(1-p_2)}=\frac{p_2-p_1}{(1-p_1)(1-p_2)}>0$$

分子按假设为正、分母两因子都为正。

**证法三（你在第 2 章已经证过了）**：Ex 2.17（书页 36，式 (2.50)）令 $a=\ln\frac{p}{q}$、$q=1-p$，
要你证 $p=\dfrac{1}{1+\exp(-a)}$ —— **那个 $a$ 就是 log odds，那个函数就是 logistic**。
解答在书页 41-42（式 (2.64)-(2.67)），并给出 $\dfrac{1}{1+e^{-a}}=\dfrac{1}{2}\bigl(\tanh(a/2)+1\bigr)$。
$\ln$ 严格递增、logistic 严格递增，复合仍严格递增 —— **同一件事的第三个写法**。

于是对任意两个概率：

$$p_1<p_2\iff O_1<O_2\iff a_1<a_2$$

「比较概率」「比较 odds」「比较 log odds」是**同一个比较**，只是坐标不同。

## 3. 为什么贝叶斯要换到这个坐标

两个互斥且穷尽的假设 $S$、$\bar S$，数据 $D$。分别写贝叶斯定理再相除：

$$\underbrace{\frac{P(S\mid D)}{P(\bar S\mid D)}}_{\text{后验 odds}}
=\underbrace{\frac{P(D\mid S)}{P(D\mid \bar S)}}_{\text{似然比}}\times
\underbrace{\frac{P(S)}{P(\bar S)}}_{\text{先验 odds}}$$

**分母 $P(D)$ 消掉了** —— 这就是全部好处。取对数后乘法变加法：

$$\log\frac{P(S\mid D)}{P(\bar S\mid D)}=\log\frac{P(D\mid S)}{P(D\mid\bar S)}+\log\frac{P(S)}{P(\bar S)}$$

**这一式你在第 2 章证过**：Ex 2.18（书页 36，式 (2.51)），MacKay 称之为
"the log posterior probability ratio"。Ex 2.19 是它的两组数据版本 —— 独立证据的 log 似然比**直接相加**。

一句话：**odds 是那个让「贝叶斯更新 = 乘一个数」、「log odds 下 = 加一个数」的坐标，
而那个数就是似然比，只由数据与似然决定、与先验无关。**

## 4. 用在 §3.4（Ex 3.4）上

你的写法是先算后验再与先验比。把它化到 odds 坐标：

$$P(A\mid R)=\frac{P}{1.2-0.2P}\;\Longrightarrow\;1-P(A\mid R)=\frac{1.2(1-P)}{1.2-0.2P}$$

$$\frac{P(A\mid R)}{1-P(A\mid R)}=\frac{P}{1.2(1-P)}=\underbrace{\frac{1}{1.2}}_{=\,1/(2p_O)\,=\,0.8333}\times\frac{P}{1-P}$$

似然比 $0.8333$ 作为**与 $P$ 无关的常数因子**掉了出来 —— 正是书页 55 的 (3.26)。数值验证：

| 先验 $P$ | 0.01 | 0.1 | 0.3 | 0.5 | 0.8 | 0.99 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 后验 odds ÷ 先验 odds | 0.8333 | 0.8333 | 0.8333 | 0.8333 | 0.8333 | 0.8333 |

由第 2 节的单调性：

$$P(A\mid R)<P\iff \text{后验 odds}<\text{先验 odds}\iff \text{似然比}<1$$

## 5. 适用条件：似然比这个判据只在**两个**假设时是 prior-free 的

一般地，$P(S\mid D)>P(S)\iff P(D\mid S)>P(D)=\sum_i P(D\mid S_i)P(S_i)$ ——
即「该假设的似然 > 所有假设似然的**先验加权平均**」。

- **两个假设**：那个平均只含 $S$ 与 $\bar S$，$P(S)$ 恰好约干净，退化为 $P(D\mid S)>P(D\mid\bar S)$，**与先验无关**。
- **三个以上**：约不干净，判据会依赖其它假设的先验。Ex 3.1 / 3.2 的三个骰子就是这种情形 ——
  那里只能算完整的后验，不能只报一个「似然比」。

## 6. 书里的出处一览

| 书页 | 式 | 内容 |
| ---: | --- | --- |
| 36 | (2.50) | Ex 2.17：$a=\ln\frac{p}{q}\Rightarrow p=\frac{1}{1+e^{-a}}$（log odds ↔ logistic） |
| 41-42 | (2.64)-(2.68) | 上题解答，含 $\frac{1}{1+e^{-a}}=\frac12(\tanh(a/2)+1)$ 与 base-2 版本 $p=\frac{1}{1+2^{-b}}$ |
| 36 | (2.51) | Ex 2.18：log 后验概率比 = log 似然比 + log 先验概率比 |
| 36 | —— | Ex 2.19：两组条件独立数据，log 似然比相加 |
| 53 | —— | "The odds may be hundreds to one against it"（$H_0$ 可以输得很惨） |
| 55 | (3.26) | §3.4 的似然比 $\frac{1}{2p_O}=0.83$ |
| 202 | —— | "the odds are a billion to one in favour of $H_0$, assuming we start from **even odds**" |
| 264 | (18.16) | 正式命名 "log odds"，又称 "**weight of evidence** in favour of $H_1$" |
