#!/usr/bin/env python3
"""Paste the real output of every command into the box under it.

In a lesson page, a command block followed by

    <details><summary>...</summary>

    <!-- expected -->
    ```
    ```

gets its (empty or stale) code block replaced with what the command prints.
`<!-- expected head=6 tail=2 -->` keeps only the first and last lines of a long
output, with a "  ..." line in between. Run it after changing a lesson.

Usage: python3 tools/fill-expected.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOX = re.compile(
    r"(```\npython3 (?P<script>lessons/[\w-]+/lesson\.py)(?P<args>[^\n]*)\n```\n+"
    r"<details><summary>[^\n]*</summary>\n+"
    r"<!-- expected(?P<options>[^>]*?) -->\n)```\n.*?```", re.S)


def output(script, args, options):
    result = subprocess.run([sys.executable, script, *args.split()], cwd=ROOT, capture_output=True, text=True)
    lines = (result.stdout + result.stderr).rstrip("\n").split("\n")
    head = re.search(r"head=(\d+)", options)
    tail = re.search(r"tail=(\d+)", options)
    if head:
        keep_tail = int(tail[1]) if tail else 0
        if len(lines) > int(head[1]) + keep_tail + 1:
            lines = lines[:int(head[1])] + ["  ..."] + (lines[-keep_tail:] if keep_tail else [])
    return "\n".join(line.rstrip() for line in lines)


def main():
    filled = 0
    for page in sorted(ROOT.glob("lessons/*/README.md")):
        text = page.read_text()

        def replace(match):
            nonlocal filled
            filled += 1
            return f"{match[1]}```\n{output(match['script'], match['args'], match['options'])}\n```"

        new = BOX.sub(replace, text)
        if new != text:
            page.write_text(new)
            print(f"updated  {page.relative_to(ROOT)}")
    print(f"{filled} boxes filled")


if __name__ == "__main__":
    main()
