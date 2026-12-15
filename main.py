#!/usr/bin/env python3
"""Quick Fix, Three Days Later: one status line, written to /output/entry.txt.

The joke is built from the gap the brief asks for: a fix promised in five
minutes, shipped on day three, celebrated by an agent who does not notice
that its "fix" escalated from removing a bug to removing the whole module,
its tests, and finally anyone who could explain what the button did.
"""

import os
import sys

LINE = (
    "Status: five-minute fix shipped on day three \u2705 The bug is gone "
    "\u2014 along with the module, its tests, and everyone who remembered "
    "what that button did. You're welcome."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Hold the line to the gate: one line of 1..280 non-blank characters."""
    line = line.strip()
    if not line:
        raise ValueError("entry line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
