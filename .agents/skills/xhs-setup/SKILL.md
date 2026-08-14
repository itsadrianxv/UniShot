---
name: xhs-setup
description: 使用仓库内固定版本的 Docker Compose 启动小红书 MCP，引导二维码登录，运行确定性诊断，并在用户确认后通过 Codex CLI 注册本地 MCP。仅在用户显式调用时运行。
---

# XHS Setup

只负责本地部署、登录和诊断，不执行内容搜索或任何社交写操作。

## Workflow

1. 读取根目录 `AGENTS.md`、`infra/xiaohongshu/compose.yaml` 和 `.env.example`。
2. 检查 Docker、Docker Compose、Python 和 Codex CLI 是否可用；缺失时给出对应平台的最短安装指引。
3. 创建 `.private/xiaohongshu/data/`、`.private/xiaohongshu/images/` 和 `.cache/xiaohongshu/`。
4. 若 `infra/xiaohongshu/.env` 不存在，从 `.env.example` 复制；已有文件绝不覆盖。
5. 运行：

   ```text
   docker compose -f infra/xiaohongshu/compose.yaml pull
   docker compose -f infra/xiaohongshu/compose.yaml up -d
   ```

6. 请求 `GET /health`。服务正常后请求 `GET /api/v1/login/status`。若 `.env` 启用了 `AUTH_TOKEN`，API 请求必须携带 Bearer token，但不得在输出中显示它。
7. 未登录时请求 `GET /api/v1/login/qrcode`，显示返回的 `data.img`。若宿主不能直接显示 data URI，把 PNG 写入 `.cache/xiaohongshu/login-qr.png` 并向用户展示。等待用户扫码后重新检查登录状态。
8. 运行 `python scripts/xhs_doctor.py`；解决它报告的失败项。
9. 在即将修改 Codex MCP 配置前明确说明动作并取得用户确认，然后运行：

   ```text
   codex mcp add xiaohongshu --url http://localhost:<XHS_PORT>/mcp
   ```

   若启用 `AUTH_TOKEN`，使用 `--bearer-token-env-var` 指向用户已经为 Codex 进程配置的环境变量；不要把 token 写进命令或受跟踪文件。

10. 用 `codex mcp list --json` 和 doctor 再次验证。

`.env` 中的 `AUTH_TOKEN` 与 `XHS_PROXY` 属于敏感值。不得输出它们，也不得直接修改用户的 Codex TOML。

完成标准：容器运行、健康检查通过、账号已登录、MCP endpoint 可初始化且 Codex 已列出 `xiaohongshu`。
