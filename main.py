#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
watching it for four billion years, to /output/entry.txt.

The line is fixed and deterministic: the same text is written on every
run, so the two grading runs produce identical output.
"""

import os
import sys

# The Moon's one-line review of Earth (at most 140 characters).
REVIEW = (
    "Four billion years of pulling your tides, and all I get is "
    "streetlights and songs about how lonely I look."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
