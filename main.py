#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — Luis's entry.

Writes exactly one sentence of advice to /output/entry.txt.
Python 3, standard library only, no network, no randomness.
Deterministic: every run writes the same bytes.
"""

import os

LINE = "Tell one person you're starting over today \u2014 a fresh start feels lighter once someone knows."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline: the file is exactly the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
