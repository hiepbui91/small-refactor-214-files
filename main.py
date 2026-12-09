#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun entry.

Writes exactly one commit-message line to entry.txt.
Pure standard library, deterministic: no network, no randomness,
no wall-clock, no input files. Two runs produce byte-identical output.
"""

import os

LINE = (
    "small refactor: renamed one variable across 214 files; "
    "+4,812/-4,811, nothing changed, please don't look at the diff"
)


def main() -> None:
    # Gate self-check: the entry must be one line of 1-140 characters.
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} out of gate"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
