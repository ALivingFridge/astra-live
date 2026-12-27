# Astra Live

[English](README.md) · [项目约定原文](kit/AGENTS.md)

> 图先停一下，我想看看按重量统计会怎样。库存编号照常核。

在这个例子里，用户只暂停了画图。按件数画的旧图不能再交，是否改用重量还没定，核对编号的工作可以继续。等到第二天再打开项目，我希望一眼就能看出哪件事还要等我决定。

我把 **Lauren Tan 的 [pstack](kit/ORIGIN.md)** 适配成了一套供单个 Agent 使用的中文项目约定。项目目录里有 8 个 Skill，外面另附一个 Python 工具，负责核对原版文件和导出项目副本。

## 这次改口该怎么记

[演示材料](examples/change.json)里有三条虚构的决策记录。

1. `request-01` 要求按件数画图，另行核对库存编号。
2. `request-02` 暂停画图。下次接手时，旧图必须从待交付清单里撤下。
3. `inventory.csv` 那条记录把编号核验标为完成。图表用什么单位仍待决定。

在仓库根目录运行下面的命令。演示需要 macOS 或 Linux、Bash 和 Python 3.11 或更高版本。

```sh
python3 -IB cli.py demo
```

程序调用[日志脚本](kit/.agents/skills/poteto-mode/references/show-me-your-work/scripts/log.sh)，把三条记录写入临时 TSV 文件，再读回来逐项比对。输出会标记 `simulation: true` 和 `model_called: false`。“编号已核对”是示例里的文字。演示没有读取真实库存，也没有调用模型检验 Agent 能否遵守约定。

## 单独开一个试用项目

先读[套件说明](kit/README.md)，给试用项目选一个尚不存在的目录。导出工具会拒绝覆盖已有目录。

```sh
python3 -IB cli.py verify
python3 -IB cli.py export live-trial
python3 -IB cli.py verify live-trial
```

第一条命令检查原版套件，最后一条用同一份[清单](manifest.json)检查刚导出的副本。两次都检查 59 个文件的内容、8 个 Skill 的声明、125 个本地链接和上游许可。**开始工作前先核验一次。** 后续加入自己的项目文件，目录自然会与原始清单产生差异。

在兼容的宿主中单独打开 `live-trial`，保留隐藏的 `.agents/` 目录，在宿主里选择模型。导出工具不修改全局设置。能否顺利接续取决于之前保存了哪些记录。

## 从哪几个文件读起

遇到开头的请求，可以先看 [pause-safely](kit/.agents/skills/pause-safely/SKILL.md) 如何处理局部暂停。换个会话继续工作时，读 [session-pickup](kit/.agents/skills/session-pickup/SKILL.md)。交付前要回到原件核对，可参考 [prove-it-works](kit/.agents/skills/prove-it-works/SKILL.md)。[适配说明](kit/ORIGIN.md)列出了 8 个 Skill 的来源和取舍。

这里有两个版本号。`2.0 RC4.1` 是保留的中文套件版本，`0.1.0rc1` 是外层核验和导出工具的版本。要长期使用这个工具，可以在虚拟环境中执行 `python3 -m pip install .`，然后运行 `astra-kit verify`。从源码运行 `python3 -IB -m unittest discover -s tests -v` 可执行测试。

中文适配和配套工具由 **ALivingFridge** 完成。[发行记录](docs/origin.md)说明了原始归档和 AI 辅助整理的范围。仓库同时保留了[上游 MIT 许可](kit/LICENSE.pstack)和[配套工具许可](LICENSE)。

[项目日志与隐私](SECURITY.md) · [如何贡献](CONTRIBUTING.md)
