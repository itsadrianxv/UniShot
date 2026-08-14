---
name: xhs-sync
description: 按 full 或 delta 模式读取 WATCHLIST，通过小红书 MCP 搜索申请经验，把原始响应留在本地缓存，并将新帖子逐篇整理为可追溯 Markdown。只读外部内容，仅在用户显式调用时运行。
---

# XHS Sync

完整读取根目录 `docs/xiaohongshu-research.md` 后执行。该协议定义证据边界、full/delta 语义、缓存位置和 worker 所有权。

## Workflow

1. 读取 `AGENTS.md`、`WATCHLIST.md`、`templates/XHS_NOTE.md` 和现有 `INDEX.md`。
2. 确认用户选择 `full` 或 `delta`。先运行 `python scripts/xhs_doctor.py`；服务或登录失败时停止并引导调用 `$xhs-setup`。
3. 创建 `.cache/xiaohongshu/runs/<run-id>/`。原始搜索结果、详情、图片和运行元数据只写入该目录。
4. full 遍历所有启用关键词及声明时间窗。delta 必须从 `.cache/xiaohongshu/state.json` 读取上次成功时间；没有游标时停止并提示先运行 full。
5. 对每个关键词调用 MCP 搜索能力，优先按最新排序。按照 `source_id` 与现有 `notes/` 去重。
6. 获取每个新帖的详情、必要图片和有决策价值的评论。不得调用收藏、点赞、评论、回复或发布工具。
7. 把互不重叠的帖子批次派给后台 agents。每个 worker：
   - 读取共享协议和 `templates/XHS_NOTE.md`；
   - 从正文、图片和评论提取与申请有关的信息；
   - 只创建 `workspace/research/experience/xiaohongshu/notes/xhs-<source_id>.md`；
   - 不修改 INDEX、WATCHLIST、状态或其他 worker 的文件；
   - 不记录头像、IP 归属地或无关用户标识。
8. 等待所有 worker 完成，检查 source_id 唯一且 Markdown 字段完整。
9. 只有整轮成功后才更新 `.cache/xiaohongshu/state.json`，然后运行：

   ```text
   python scripts/rebuild_xhs_index.py
   ```

10. 报告关键词范围、新增数量、跳过数量、失败项和缓存路径。

已存在的逐帖 Markdown 默认跳过，不实现覆盖或自动合并。需要重做时由用户删除对应文件后重新同步。

完成标准：所有成功处理的新帖都有独立 Markdown，INDEX 已重建，delta 游标只在完整成功后推进。

