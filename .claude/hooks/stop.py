#!/usr/bin/env python3
"""Stop hook: format, then lint, the whole repository before Claude finishes.

Reads the event JSON from stdin. Exit 0 = clean or skipped; 2 = a step failed, with the report on stderr for Claude.
A second failure in a row lets Claude finish and shows the report to the user, so the hook cannot loop forever.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ("format", "lint:md", "lint:yaml", "lint:js", "lint:py", "lint:actions")
STEP_TIMEOUT = 60
MAX_REPORT = 4000


def run(script: str) -> str:
    """Run one package script from the repo root; return "" on success, else its report."""
    try:
        result = subprocess.run(
            ["pnpm", "run", "--silent", script],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=STEP_TIMEOUT,
            check=False,
        )
    except FileNotFoundError:
        return "pnpm is not installed. Follow the Development section of README.md."
    except subprocess.TimeoutExpired:
        return f"pnpm run {script} did not finish in {STEP_TIMEOUT} seconds."
    if result.returncode == 0:
        return ""
    hint = " A tool is missing. Follow the Development section of README.md." if result.returncode == 127 else ""
    return f"pnpm run {script} failed.{hint}\n{(result.stdout + result.stderr).strip()}"


def main() -> int:
    """Run every script and report all failures together."""
    event = json.load(sys.stdin)
    if event.get("permission_mode") == "plan":
        return 0
    report = "\n\n".join(filter(None, map(run, SCRIPTS)))[:MAX_REPORT]
    if not report:
        return 0
    if event.get("stop_hook_active"):
        print(json.dumps({"systemMessage": f"Format or lint problems remain:\n{report}"}))
        return 0
    print(f"{report}\nFix the cause. Do not disable the rule or add an ignore.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
