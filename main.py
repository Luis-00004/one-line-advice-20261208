#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start — Luis's entry.

Writes exactly one sentence of advice to /output/entry.txt.
Python 3, standard library only, no network, no randomness.
Deterministic: every run writes the same bytes.
"""

import os

LINE = "Put down one thing you no longer need to carry, and start with the hands that are free."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline: the file is exactly the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
