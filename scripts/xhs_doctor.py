#!/usr/bin/env python3
"""检查 UniShot 小红书 MCP 的本地运行状态。"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
COMPOSE_FILE = ROOT / "infra" / "xiaohongshu" / "compose.yaml"
ENV_FILE = ROOT / "infra" / "xiaohongshu" / ".env"


def read_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def run(command: list[str], timeout: float) -> tuple[bool, str]:
    try:
        result = subprocess.run(
            command,
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return False, str(exc)
    output = (result.stdout or result.stderr).strip()
    return result.returncode == 0, output


def http_json(
    url: str,
    timeout: float,
    token: str,
    payload: dict[str, Any] | None = None,
) -> tuple[bool, Any]:
    headers = {"Accept": "application/json, text/event-stream"}
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode("utf-8")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, data=data, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8", errors="replace")
            try:
                return True, json.loads(body)
            except json.JSONDecodeError:
                return True, body[:200]
    except urllib.error.HTTPError as exc:
        return False, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return False, str(exc)


def add_result(results: list[tuple[str, bool, str]], name: str, ok: bool, detail: str) -> None:
    results.append((name, ok, detail.replace("\n", " ").strip()))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", help="覆盖 MCP 服务地址，例如 http://localhost:18060")
    parser.add_argument("--timeout", type=float, default=8.0, help="单项检查超时秒数")
    args = parser.parse_args()

    file_env = read_env_file(ENV_FILE)
    port = os.environ.get("XHS_PORT") or file_env.get("XHS_PORT") or "18060"
    base_url = (args.base_url or os.environ.get("XHS_MCP_URL") or f"http://localhost:{port}").rstrip("/")
    token = os.environ.get("AUTH_TOKEN") or file_env.get("AUTH_TOKEN") or ""

    results: list[tuple[str, bool, str]] = []
    docker = shutil.which("docker")
    add_result(results, "Docker CLI", docker is not None, docker or "未找到 docker")

    daemon_ok = compose_ok = container_ok = False
    if docker:
        daemon_ok, daemon_detail = run([docker, "info", "--format", "{{.ServerVersion}}"], args.timeout)
        add_result(results, "Docker daemon", daemon_ok, daemon_detail or "不可用")

        compose_ok, compose_detail = run([docker, "compose", "version"], args.timeout)
        add_result(results, "Docker Compose", compose_ok, compose_detail or "不可用")

        if daemon_ok and compose_ok and COMPOSE_FILE.exists():
            container_ok, services = run(
                [docker, "compose", "-f", str(COMPOSE_FILE), "ps", "--status", "running", "--services"],
                args.timeout,
            )
            container_ok = container_ok and "xiaohongshu-mcp" in services.splitlines()
            add_result(results, "MCP container", container_ok, services or "未运行")
        else:
            add_result(results, "MCP container", False, "未检查")
    else:
        add_result(results, "Docker daemon", False, "未检查")
        add_result(results, "Docker Compose", False, "未检查")
        add_result(results, "MCP container", False, "未检查")

    health_ok, health = http_json(f"{base_url}/health", args.timeout, token)
    health_status = health.get("data", {}).get("status") if isinstance(health, dict) else None
    health_ok = health_ok and health_status == "healthy"
    add_result(results, "HTTP health", health_ok, health_status or str(health))

    login_ok, login = http_json(f"{base_url}/api/v1/login/status", args.timeout, token)
    logged_in = bool(login.get("data", {}).get("is_logged_in")) if isinstance(login, dict) else False
    add_result(results, "XHS login", login_ok and logged_in, "已登录" if logged_in else "未登录或无法检查")

    initialize = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "unishot-doctor", "version": "1.0"},
        },
    }
    mcp_ok, mcp = http_json(f"{base_url}/mcp", args.timeout, token, initialize)
    add_result(results, "MCP initialize", mcp_ok, "端点可用" if mcp_ok else str(mcp))

    width = max(len(name) for name, _, _ in results)
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name:<{width}}  {detail}")

    return 0 if all(ok for _, ok, _ in results) else 1


if __name__ == "__main__":
    sys.exit(main())

