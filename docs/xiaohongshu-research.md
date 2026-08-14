# Xiaohongshu Research Protocol

本文档是 `xhs-sync` 与 `xhs-topic-report` 共用的本地经验库协议。

## Evidence Boundary

- 小红书正文、图片和评论只产生 `experience` 信号。
- 截止日期、费用、材料、课程、签证和学校政策必须回到官方来源核验。
- 原始响应写入 `.cache/xiaohongshu/`；登录态和 cookies 写入 `.private/xiaohongshu/`。
- 受 Git 跟踪的内容只包含逐帖 Markdown、`INDEX.md` 和专题报告。
- 流程不执行收藏、点赞、评论、回复或发布。

## Sync Modes

### full

遍历 `WATCHLIST.md` 中所有启用的关键词及各自时间窗。full 只表示覆盖声明的矩阵和范围，不表示穷尽平台内容。

### delta

从 `.cache/xiaohongshu/state.json` 读取上次成功运行时间，只处理此后发现的新内容。没有游标时停止并提示先运行 full。

两种模式都按 `source_id` 去重。已存在的逐帖 Markdown 不覆盖；需要重做时由用户删除对应文件后重新同步。

## Worker Ownership

- 主 agent 读取 WATCHLIST、执行搜索、去重、分批和最终索引重建。
- 后台 agents 各自处理互不重叠的一批帖子，只写 `notes/` 中的新文件。
- 后台 agents 不修改 `INDEX.md`、WATCHLIST 或运行状态。
- 主 agent 在全部批次完成后更新 `.cache/xiaohongshu/state.json`，再运行 `scripts/rebuild_xhs_index.py`。

## Normalization

每帖使用 `templates/XHS_NOTE.md`。摘要正文和图片中的关键信息，提取与申请有关的经验信号，只保留有决策价值的评论；不要把原始 JSON 或整篇内容机械复制进 Markdown。

文件名使用 `xhs-<source_id>.md`。不得记录头像、IP 归属地或与申请研究无关的用户标识。

