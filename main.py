#!/usr/bin/env python3
"""Writes the funniest 'Did you run the tests?' excuse to /output/entry.txt.

One line, deterministic, stdlib only, no network access.
"""

import os

LINE = "I ran the tests in a parallel branch where they all pass \u2014 we just shipped the wrong one."


def main():
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty or whitespace-only")
    if not (1 <= len(line) <= 140):
        raise ValueError(f"line length {len(line)} out of range 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
