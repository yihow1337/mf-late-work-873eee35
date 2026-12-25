#!/usr/bin/env python3
"""Emit exactly one one-line excuse for being late to work.

The excuse is the single line held in entry.txt beside this file:

    I got stuck behind a funeral procession — for my motivation.

We read that line, strip any trailing whitespace/newline an editor might
have left, and write the exact UTF-8 bytes to the output directory. There is
no randomness and no clock read anywhere, so the program is fully
deterministic: identical bytes on every run, as the gate requires.
"""

import os
import sys


def excuse() -> str:
    """Return the excuse: the first non-empty line of the sibling entry.txt."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as fh:
        return fh.read().strip()


def output_path() -> str:
    """Resolve the artifact path: $MAKEFUN_OUTPUT_DIR or /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = excuse()
    with open(output_path(), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
