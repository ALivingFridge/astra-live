# Astra Live · 单执行者项目工作流

**作者与维护者 · ALivingFridge**

我基于 Lauren Tan 的 pstack 适配了中文单执行者工作流，并开发了核验和导出工具。

[English](README.md) · [原项目约定](kit/AGENTS.md) · [上游与改动](kit/ORIGIN.md)

一个项目同时要画发货量图、核对编号。用户中途说“图先停一下，我想比较按重量统计的方案，编号照常核”。这时，旧的件数图不再作为定稿，编号核对仍可继续。接续时需要知道哪一项已完成、哪一项还在等决定。

Astra Live 将这些做法写成项目级约定和 8 个中文 Skill。本仓库保留原版 2.0 RC4.1，外层的核验与导出工具另用 0.1.0rc1 版本号。

## 先看演示

macOS 或 Linux，Python 3.11 及以上。日志演示需要 Bash。

```sh
python3 -IB cli.py verify
python3 -IB cli.py demo
```

第一条核对 59 份文件的摘要、8 个 Skill 的名称与说明、125 个本地链接和上游许可。第二条用真实脚本写入并读回三行[虚构决定](examples/change.json)。演示没有调用模型，不证明宿主自动加载、跨会话恢复或效果提升。

## 单独试用

先读[项目约定](kit/AGENTS.md)，再向新目录导出，已有目录不会覆盖。

```sh
python3 -IB cli.py export live-trial
python3 -IB cli.py verify live-trial
```

在宿主中单独打开导出的 live-trial，保留隐藏的 .agents 目录。目录核验针对刚导出的原始版本，开始工作后增加文件会触发差异。日常版本和历史记录不自动迁移。工具不会自动安装到全局目录、切换模型或后台值守。

| 什么时候用 | 对应 Skill |
| --- | --- |
| 复杂项目选择处理方法 | poteto-mode |
| 没有现成方案，需要验证路径 | figure-it-out |
| 重要选择需要先比较小样 | prototype |
| 已授权持续推进且有可观察终点 | autonomous-run |
| 暂停某一项，保留现场 | pause-safely |
| 根据原件和已有记录接续 | session-pickup |
| 按实际入口核验交付结果 | prove-it-works |
| 区分实验设计、指标与可支持的结论 | research-eval |

可选安装 `python3 -m pip install .` 后用 `astra-kit verify`。源码测试命令为 `python3 -IB -m unittest discover -s tests -v`。

本项目基于 Lauren Tan 的 pstack 适配。保留[上游许可](kit/LICENSE.pstack)与[逐项来源](kit/ORIGIN.md)。[来源说明](docs/origin.md) · [隐私](SECURITY.md) · [贡献](CONTRIBUTING.md)
