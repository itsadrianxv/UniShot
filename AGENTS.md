# AGENTS

## Language and Encoding

- 文档、注释和 agent 回答默认使用中文。
- 目录名、文件名和结构化字段使用英文。
- 文本文件统一使用 UTF-8。

## Workspace

- 先读取根目录 `CONTEXT.md`，统一使用其中的领域术语。
- 申请者事实只写入 `workspace/APPLICANT.md`，目标和约束只写入 `workspace/GOALS.md`。
- 项目事实写入 `workspace/programs/<institution>/<program>/PROGRAM.md`。
- 当前候选状态和排序只以 `workspace/selection/STATE.md` 为准。
- 使用根目录 `templates/` 创建重复对象，不复制维护另一套模板。

## Volatile Facts

- 学费、截止日期、课程、学制、签证、毕业安排和申请政策属于易变事实。
- 易变事实用于排除、排序或申请计划前，必须核对官方来源并记录 `verified_at`。
- 需要复核时直接调用 `research`；核验期间把受影响 Candidate 设为 `conditional`，不要创造新的 Candidate 状态。
- 用户转述的官方规则只作为研究线索。用户本人的背景、偏好和经历可作为 `applicant` 来源直接记录。

## Evidence

- `source_type` 只允许 `official`、`applicant`、`experience`、`inference`。
- 官方规则以 `official` 来源为准；小红书和其他申请者经验只能产生 `experience` 信号。
- 推断必须显式标记为 `inference`，并写明可能使结论翻转的新信息。

## Research

- 通用研究必须由后台 agent 执行，并写入 `workspace/research/reports/` 下的单个 Markdown 报告。
- 后台 research agent 不得修改 `PROGRAM.md` 或 `workspace/selection/`；主 agent 读取报告后更新核心状态。
- `select-programs` 只读取已经规范化的小红书 Markdown，不自行调用小红书 MCP。

## Background Agents

- 使用 Codex collaboration 工具直接派发和管理后台 agent：`spawn_agent`、`followup_task`、`list_agents`、`wait_agent`。
- 不要在终端执行工具中间接调用 collaboration 工具。
- 只用 `wait_agent` 等待后台 agent；终端进程的 wait 接口只等待真实命令进程。
- 只有派发成功后才能声称后台 agent 已启动；工具不可用时立即说明限制。

## Xiaohongshu

- 只有显式调用 `xhs-setup`、`xhs-sync` 或 `xhs-topic-report` 时才进入小红书流程。
- 原始 JSON、图片、登录态和运行缓存分别写入 `.cache/xiaohongshu/` 与 `.private/xiaohongshu/`。
- Git 中只保留逐帖 Markdown、Markdown 索引和专题报告。
- 小红书流程只读外部内容，不收藏、点赞、评论、回复或发布。
