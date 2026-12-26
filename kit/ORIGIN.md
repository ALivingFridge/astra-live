# 来源与适配

RC4.1 从 RC4 发行包独立修订。主要依据是 Lauren Tan 的 [pstack 0.15.51](https://github.com/cursor/plugins/tree/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack)，同时核对了 [poteto 0.9.0](https://github.com/poteto/plugins/tree/74dd2291e8e37b12fd6dc49b2acbd655c6bdaf12/pstack)。保留 [MIT 许可](LICENSE.pstack)。

| Codex 项目技能 | 来自 pstack 的方法及本地取舍 |
|---|---|
| [poteto-mode](.agents/skills/poteto-mode/SKILL.md) | 按任务选择做法。正文和回复沿用 [Unslop](.agents/skills/poteto-mode/references/methods/unslop.md)，吸收 technical-writing 的文档取舍，保留中文语气和科研限定。 |
| [figure-it-out](.agents/skills/figure-it-out/SKILL.md) | 保留上游从界定目标到整体验证的五个环节，已有做法够用时不另拟流程。 |
| [prototype](.agents/skills/prototype/SKILL.md) | 用低成本的可试对照支持选择，不代替用户作保留的决定。 |
| [autonomous-run](.agents/skills/autonomous-run/SKILL.md) | 在活跃会话跟进实际进程和反复验证，不承诺后台唤醒。 |
| [session-pickup](.agents/skills/session-pickup/SKILL.md) | 依据现有证据接续。吸收 ketchup 的只读进度摘要与待决事项。 |
| [pause-safely](.agents/skills/pause-safely/SKILL.md) | 局部停止并保留现场，不自动提交。 |
| [prove-it-works](.agents/skills/prove-it-works/SKILL.md) | 用真实入口检验结果，复用仍有效的检查。 |
| [research-eval](.agents/skills/research-eval/SKILL.md) | 在 Eval 上补充目标和指标错位的判断。仅正式评测按需读[盲测方法](.agents/skills/research-eval/references/blind-evaluation.md)。 |

[原则](.agents/skills/poteto-mode/references/principles.md)和具体做法按需取用。需要本地决策日志时复用 show-me-your-work 的 [Bash 脚本](.agents/skills/poteto-mode/references/show-me-your-work/scripts/log.sh)及[表头](.agents/skills/poteto-mode/references/show-me-your-work/references/decision-log-template.tsv)。局部更正和[文件版本核对](.agents/skills/poteto-mode/references/freshness.md)属于本地适配。项目不包含多代理、独立裁判、外部联动或自动发布。
