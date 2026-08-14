#!/usr/bin/env python3
"""从逐帖 Markdown frontmatter 重建小红书笔记索引。"""

from __future__ import annotations

import argparse
import ast
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
XHS_ROOT = ROOT / "workspace" / "research" / "experience" / "xiaohongshu"
DEFAULT_NOTES = XHS_ROOT / "notes"
DEFAULT_OUTPUT = XHS_ROOT / "INDEX.md"


def parse_scalar(value: str) -> Any:
    value = value.strip()
    if not value:
        return ""
    if value.startswith("[") and value.endswith("]"):
        try:
            parsed = ast.literal_eval(value)
            return parsed if isinstance(parsed, list) else [str(parsed)]
        except (ValueError, SyntaxError):
            inner = value[1:-1].strip()
            return [part.strip().strip('"').strip("'") for part in inner.split(",") if part.strip()]
    return value.strip('"').strip("'")


def parse_frontmatter(path: Path) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("缺少 YAML frontmatter")
    try:
        end = next(index for index, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration as exc:
        raise ValueError("frontmatter 未闭合") from exc

    data: dict[str, Any] = {}
    current_list: str | None = None
    for raw_line in lines[1:end]:
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("-") and current_list:
            data.setdefault(current_list, []).append(parse_scalar(stripped[1:]))
            continue
        if ":" not in raw_line:
            continue
        key, value = raw_line.split(":", 1)
        key = key.strip()
        parsed = parse_scalar(value)
        data[key] = parsed
        current_list = key if parsed == "" and key in {"keywords", "programs"} else None
        if current_list is not None:
            data[key] = []
    return data


def as_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item) for item in value if str(item)]
    return [str(value)] if value else []


def escape_cell(value: Any) -> str:
    return str(value or "").replace("|", "\\|").replace("\n", " ").strip()


def escape_label(value: Any) -> str:
    return escape_cell(value).replace("]", "\\]")


def build_index(notes_dir: Path) -> tuple[str, int]:
    records: list[tuple[Path, dict[str, Any]]] = []
    seen: dict[str, Path] = {}
    errors: list[str] = []

    for path in sorted(notes_dir.glob("*.md")):
        try:
            data = parse_frontmatter(path)
            source_id = str(data.get("source_id", "")).strip()
            if not source_id:
                raise ValueError("source_id 为空")
            if source_id in seen:
                raise ValueError(f"source_id 与 {seen[source_id].name} 重复")
            seen[source_id] = path
            records.append((path, data))
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{path.name}: {exc}")

    if errors:
        raise ValueError("\n".join(errors))

    records.sort(
        key=lambda item: (
            str(item[1].get("published_at", "")),
            str(item[1].get("captured_at", "")),
            str(item[1].get("source_id", "")),
        ),
        reverse=True,
    )

    lines = [
        "# Xiaohongshu Notes Index",
        "",
        "本文件由 `python scripts/rebuild_xhs_index.py` 生成。请勿手工维护。",
        "",
    ]
    if not records:
        lines.append("当前没有规范化笔记。")
        lines.append("")
        return "\n".join(lines), 0

    lines.extend(
        [
            f"共 {len(records)} 篇规范化笔记。",
            "",
            "| Title | Author | Published | Captured | Keywords | Programs | Source | Note |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for path, data in records:
        title = escape_label(data.get("title") or data["source_id"])
        url = str(data.get("url", "")).strip()
        source = f"[原帖]({url})" if url else ""
        note = f"[Markdown](notes/{path.name})"
        lines.append(
            "| "
            + " | ".join(
                [
                    title,
                    escape_cell(data.get("author")),
                    escape_cell(data.get("published_at")),
                    escape_cell(data.get("captured_at")),
                    escape_cell(", ".join(as_list(data.get("keywords")))),
                    escape_cell(", ".join(as_list(data.get("programs")))),
                    source,
                    note,
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines), len(records)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notes-dir", type=Path, default=DEFAULT_NOTES)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true", help="只验证，不写入 INDEX.md")
    args = parser.parse_args()

    try:
        content, count = build_index(args.notes_dir)
        if not args.check:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(content, encoding="utf-8", newline="\n")
        print(f"已验证 {count} 篇笔记" + ("" if args.check else f"，并写入 {args.output}"))
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"索引重建失败：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
