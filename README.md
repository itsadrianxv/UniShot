<div align="center">
<h1> UniShot</h1>
</div>

<div align="center">
  <h3>AI时代，申请本硕博留学项目<strong>不必通过中介</strong></h3>
  <h3>用好你的 agent，diy 投递，省钱、上心</h3>
</div>

本仓库提供了一套用来组织 diy 申请留学项目所需文件的方案。你可以 clone 下来，使用仓库内的 skills 与你的 agent 讨论选校方案、撰写文书、备齐所有文件并制定投递计划。项目用到[小红书MCP](https://github.com/xpzouying/xiaohongshu-mcp)来获取一些有关申请的经验之谈/面经/小道消息。欢迎 fork，注意不要把个人信息推送到 Github :)

## 快速开始

1. 克隆仓库并用你的 agent（Claude Code / Codex 等）打开仓库根目录。
2. 直接描述你的背景和目标；agent 会通过访谈补齐 `workspace/APPLICANT.md` 与 `workspace/GOALS.md`。
3. 给出初步候选项目池，调用 `$select-programs` 或直接要求 Codex 完成选校与申请组合。
4. 如需使用小红书经验信号，依次调用 `$xhs-setup`、`$xhs-sync` 和 `$xhs-topic-report`。

## Skills

| Skill | 作用 | 调用方式 |
| --- | --- | --- |
| `select-programs` | 从目标方向和初步候选池形成完整选校决策包 | 可自动触发 |
| `research` | 用后台 agent 核验官方事实并保存带引用报告 | 可自动触发 |
| `xhs-setup` | 配置并诊断小红书 MCP | 显式调用 |
| `xhs-sync` | full/delta 同步经验帖并整理为 Markdown | 显式调用 |
| `xhs-topic-report` | 从本地经验库生成专题报告 | 显式调用 |

## 仓库结构

```text
.agents/skills/       Codex Skills
docs/                 跨 Skill 的共享规则
infra/xiaohongshu/    小红书 MCP Docker Compose
scripts/              确定性检查与索引脚本
templates/            所有 Skills 共用的 Markdown 模板
workspace/            申请者自己的工作区
```

小红书 MCP 使用 [xpzouying/xiaohongshu-mcp v2.5.0](https://github.com/xpzouying/xiaohongshu-mcp/releases/tag/v2.5.0)。该服务并非小红书官方产品，使用者应自行了解账号和平台风险。

## License

[MIT](LICENSE)

