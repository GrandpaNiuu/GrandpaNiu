#!/usr/bin/env python3
"""Compile every http-response-jq expression with the system jq.

Body Rewrite jq failures are silent on device (original body is kept), so a
syntax error means the ad filter never runs and nothing alarms. This gate
compiles each expression (wrapped in a def so it is parsed, not executed)
and fails on any compile error.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JQ_LINE_RE = re.compile(r"^http-response-jq\s+\S+\s+'(.*)'\s*$")
EXCLUDED_DIRS = {"Candidates", "Rejected"}


def iter_jq_expressions() -> list[tuple[Path, int, str]]:
    files = [ROOT / "Ronghemokuai.sgmodule"]
    for path in sorted((ROOT / "Rewrite" / "Sources").rglob("*.conf")):
        if EXCLUDED_DIRS & set(path.parts):
            continue
        files.append(path)
    found: list[tuple[Path, int, str]] = []
    for path in files:
        if not path.exists():
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            match = JQ_LINE_RE.match(line.strip())
            if match:
                found.append((path, lineno, match.group(1)))
    return found


def compile_one(item: tuple[Path, int, str]) -> str | None:
    path, lineno, expr = item
    proc = subprocess.run(
        ["jq", "-n", f"def __jq_syntax_check: ({expr}); empty"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode == 0:
        return None
    detail = proc.stderr.strip().splitlines()[0] if proc.stderr.strip() else "compile error"
    return f"{path.relative_to(ROOT)}:{lineno}: {detail}"


def main() -> int:
    if not shutil.which("jq"):
        print("ERROR: jq executable not found; cannot validate jq syntax", file=sys.stderr)
        return 1
    expressions = iter_jq_expressions()
    with ThreadPoolExecutor(max_workers=8) as pool:
        errors = [error for error in pool.map(compile_one, expressions) if error]
    for error in errors:
        print(f"ERROR: invalid jq: {error}", file=sys.stderr)
    if errors:
        print(f"jq syntax validation failed: {len(errors)}/{len(expressions)} expressions invalid", file=sys.stderr)
        return 1
    print(f"jq syntax validation passed: {len(expressions)} expressions compiled.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
