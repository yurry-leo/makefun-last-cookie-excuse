#!/usr/bin/env python3
"""Last Cookie Excuse.

Writes one excuse to /output/entry.txt (single line, at most
120 characters).
"""

import os
import sys

# Revised: exact numbers (3 cracks, the other 11) sell the cover story
# while quietly confessing the whole dozen was never safe.
MESSAGE = (
    "The last Christmas cookie had 3 cracks, so I ate it before it "
    "could tell the other 11 I was coming for them next."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 120, f"entry is {len(line)} chars, limit is 120"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
