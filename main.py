#!/usr/bin/env python3
"""Voice Note Silence — one reply that ends any group-chat argument.

Deterministic: writes the same line plus a newline to the output path
given as the first argument, or to /output/entry.txt with no argument
(the grader's path). No randomness, no network, no clock.
"""

import os
import sys

LINE = (
    "Whoever replies next must fairly summarize everyone's argument "
    "in a voice note. Silence in 3, 2, 1..."
)


def main(argv):
    if len(argv) > 2:
        print("usage: python3 main.py [output-path]", file=sys.stderr)
        return 2
    output_path = argv[1] if len(argv) == 2 else "/output/entry.txt"
    words = LINE.split()
    assert len(words) <= 25, f"line is {len(words)} words, limit is 25"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
