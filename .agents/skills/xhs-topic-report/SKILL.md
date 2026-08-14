---
name: xhs-topic-report
description: 从本地规范化的小红书逐帖 Markdown 中生成带来源索引的申请专题报告，不直接调用小红书 MCP。仅在用户显式调用并给出主题时运行。
---

# XHS Topic Report

完整读取根目录 `docs/xiaohongshu-research.md` 后执行。只读本地经验库，不重新搜索平台。

## Workflow

1. 明确主题、目标项目、申请周期和需要回答的问题。
2. 读取 `workspace/research/experience/xiaohongshu/INDEX.md`，筛选相关逐帖 Markdown。
3. 派发一个后台 agent，要求它读取筛选后的全部笔记并写入：

   ```text
   workspace/research/experience/xiaohongshu/reports/YYYY-MM-DD-<topic>.md
   ```

4. 报告必须：
   - 区分反复出现的信号、单个案例和作者推断；
   - 保留每条依据的 `source_id`、标题、作者、采集日期和可用链接；
   - 指出样本偏差、相互矛盾的信息和需要官方核验的事实；
   - 不把经验信号写成学校官方规则；
   - 给出它可能如何影响选校，但不自行修改 `STATE.md`。
5. 主 agent 检查所有重要结论均能回到逐帖 Markdown，再把报告路径交给用户或下游 Skill。

完成标准：报告覆盖指定主题，引用可追溯，经验与官方事实的边界清楚。

