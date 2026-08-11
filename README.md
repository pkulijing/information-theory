# information-theory

系统精读 MacKay《Information Theory, Inference, and Learning Algorithms》(ITILA, 2003) 的学习仓库，用「逆向流」方法论与 AI 配合，把读书转化为可提交、可测试的输出。

## 为什么是这本书

目标是补齐做 AI 所需的信息论与贝叶斯推断基础。ITILA 天然适配「做中学」：全书 400 多道标了难度（[1]-[5]）与推荐度（▷）的习题、大量习题当场附解答、每一部分都有可实现的算法（Huffman、算术编码、消息传递、MCMC、变分法、Hopfield 网络）。

## 核心方法论：逆向流

一条铁律贯穿全部流程：

> **每一轮交互，人类先输出，AI 才能输出。**
> 因为学习只发生在经过人类产出的环节上 —— 单向的 AI → 人类信息流，大脑全程只读，不产生学习。

AI 在这里的定位**不是讲解者，是陪练、判卷者与摩擦消除器**。完整的六步流程、AI 的禁止 / 允许行为清单，见 [CLAUDE.md](CLAUDE.md)。

## 章节分档

不做「读 / 不读」的二元取舍，用**精读 / 通读 / 索引**三档制，把「值不值得深入」的决策推迟到读过之后。各章档位与进度的单一真源是 [docs/DEVTREE.md](docs/DEVTREE.md)。

## 教材获取

`book.pdf` 不入 git（11MB 二进制）。作者 David MacKay 生前将全书免费开放下载：

- 官方主页：<http://www.inference.org.uk/mackay/itila/>

下载后放在仓库根目录并命名为 `book.pdf` 即可。

## 目录结构

```
.
├── src/itila/          # 书中算法的自实现
├── tests/              # 对应单测
├── docs/
│   ├── DEVTREE.md      # 章节分档与进度
│   └── N-第N章-中文标题/   # 每章一轮：PROMPT / PLAN / RESTATE / INTERROGATION / SUMMARY
├── MISTAKES.md         # 全局错题本
└── configs/
```

## 环境

```bash
uv sync              # 装依赖
uv run pytest        # 跑测试
uv run ruff check .  # lint
pre-commit install   # 启用 commit 闸门（首次）
```

## 开发流程

本项目遵循[全局 Constitution](https://github.com/pkulijing/claude-code-global/blob/master/GLOBAL_AGENTS.md) 中定义的「需求 - 计划 - 执行 - 总结」四步开发模式。**一章 = 一个开发轮次 = 一个 issue**，文档记录见 `docs/`。
