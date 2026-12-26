# Show me your work

只在获准写入、需要跨会话接续或事后审计时留记录。现有材料能说明决定、进度和依据就沿用。日常任务、讨论和进度查询无需建日志。

## 需要决策日志时

一个任务只保留一份。在工作目录用 `decisions.tsv`，多项独立工作可分放在 `.audit/<任务名>.tsv`。认清已有文件的归属。从项目根目录调用 [pstack 原脚本](scripts/log.sh)，首行由脚本按[原表头](references/decision-log-template.tsv)创建。

```sh
bash .agents/skills/poteto-mode/references/show-me-your-work/scripts/log.sh decisions.tsv '阶段' '决定' '依据' '证据路径' '结果'
```

传入字面参数，勿把用户原文当命令执行。只记影响后续判断的取舍、验证、改口或断点。用可查路径指向证据，必要时说明哪部分仍在等什么。保留失败和弃用方案的原因，不写私密信息或思维过程。

已有日志只追加。新会话实际接手续写时，先读末尾，再用 `start` 行标明承接的时间范围和本次工作。更正时指明替代了哪项旧决定以及影响范围。交接时按原件核对关键记录，缺证据就注明。

仅在旧结果误用的代价较高时，考虑[文件版本核对](../freshness.md)。
