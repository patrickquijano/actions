#!/usr/bin/env python3
"""PostToolUse hook: format, then lint, the file that Claude just edited.

Reads the event JSON from stdin. Exit 0 = clean or skipped; 2 = a tool failed, with the report on stderr for Claude.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BIN = ROOT / "node_modules" / ".bin"
STEP_TIMEOUT = 30
MAX_REPORT = 4000


def commands(path: str) -> list[list[str]]:
    """Return the format and lint commands for a repo-relative path; empty when no tool covers its type."""
    prettier = [str(BIN / "prettier"), "--write", "--log-level", "warn", f"./{path}"]
    suffix = Path(path).suffix
    if suffix == ".md":
        return [prettier, [str(BIN / "markdownlint-cli2"), "--no-globs", f":{path}"]]
    if suffix in {".yml", ".yaml"}:
        return [prettier, ["yamllint", "--strict", f"./{path}"]]
    if suffix in {".js", ".cjs", ".mjs", ".json", ".jsonc"}:
        return [prettier, [str(BIN / "eslint"), "--max-warnings", "0", f"./{path}"]]
    if suffix == ".py":
        return [["ruff", "format", f"./{path}"], ["ruff", "check", f"./{path}"]]
    return []


def run(command: list[str]) -> str:
    """Run one command from the repo root; return "" on success, else its report."""
    name = Path(command[0]).name
    try:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", timeout=STEP_TIMEOUT, check=False
        )
    except FileNotFoundError:
        return f"{name} is not installed. Follow the Development section of README.md."
    except subprocess.TimeoutExpired:
        return f"{name} did not finish in {STEP_TIMEOUT} seconds."
    return "" if result.returncode == 0 else f"{name} failed:\n{(result.stdout + result.stderr).strip()}"


def repo_path(file_path: str, cwd: str) -> str | None:
    """Return the repo-relative path; None when the file is missing, outside the repo, or ignored by Git."""
    target = (Path(cwd) / file_path).resolve()
    if not target.is_file() or not target.is_relative_to(ROOT):
        return None
    path = target.relative_to(ROOT).as_posix()
    ignored = subprocess.run(["git", "check-ignore", "-q", "--", path], cwd=ROOT, timeout=10, check=False)
    return None if ignored.returncode == 0 else path


def main() -> int:
    """Run the steps in order and stop at the first failure."""
    event = json.load(sys.stdin)
    path = repo_path(event["tool_input"]["file_path"], event.get("cwd", "."))
    for command in commands(path) if path else []:
        report = run(command)
        if report:
            print(f"{path}: {report[:MAX_REPORT]}", file=sys.stderr)
            print("Fix the cause. Do not disable the rule or add an ignore.", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
