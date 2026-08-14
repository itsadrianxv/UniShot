---
name: research
description: 核验会影响申请决策的事实，并把带逐项引用的结论保存为仓库内 Markdown 报告。用于学校项目、课程、费用、截止日期、申请政策、签证、毕业安排、排名或其他需要高可信一手来源的研究；所有检索和阅读工作必须派发给后台 agent。
---

# Research

始终把研究 legwork 交给一个后台 agent，让主 agent 可以继续处理不依赖该事实的工作。

## Workflow

1. 读取根目录 `AGENTS.md` 和 `templates/RESEARCH_REPORT.md`。
2. 把问题收窄为一个可核验主题；同一项目或同一政策下互相依赖的问题可以合并。
3. 选择输出路径 `workspace/research/reports/YYYY-MM-DD-<topic>.md`，slug 使用小写 ASCII kebab-case。
4. 派发后台 agent，并明确它拥有且只能创建这一份报告。
5. 主 agent 继续处理其他工作；只有下游决定确实依赖报告时才等待结果。
6. 报告返回后检查文件存在、关键结论紧邻来源、冲突和未知项已披露。

后台 agent 的任务必须包含以下要求：

- 优先查找拥有该事实的一手来源：学校、项目方、政府、监管机构、排名发布方、官方文档或第一方 API。
- 把每个关键结论追溯到具体页面，不用搜索摘要替代实际来源。
- 按 `templates/RESEARCH_REPORT.md` 写中文 Markdown。
- 记录 `verified_at`，明确冲突、页面缺失和无法确认的部分。
- 只写指定报告；不修改 `PROGRAM.md`、`workspace/selection/` 或其他核心状态。

若当前环境不能创建后台 agent，立即告诉用户该限制，不要悄悄在主 agent 中改做完整研究。

完成标准：报告已经落盘，结论可追溯，剩余不确定性足以让下游决定采用 conditional 分支。

