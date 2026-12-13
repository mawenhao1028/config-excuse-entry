#!/usr/bin/env python3
"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes a single line of text to /output/entry.txt (creating /output if needed).
"""

import os
import sys

EXCUSE = (
    "Hello world is one line. The other 400 configure the newline, which I "
    "will not ship unversioned."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    assert "\n" not in EXCUSE, "the excuse must be exactly one line"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} chars to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
