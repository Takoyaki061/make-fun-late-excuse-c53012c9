#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt.

Stdlib only. The line is 117 characters, inside the 1-140 gate.
"""

import os
import sys

LINE = (
    "Sorry I'm running late: my toddler hid one of my shoes in the "
    "fridge, right next to the milk, like it belonged there."
)


def main() -> int:
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"
    assert "\n" not in LINE, "the excuse must stay a single line"
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
