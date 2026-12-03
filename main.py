#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry writer.

Writes a single brutally honest sentence to /output/entry.txt.
Standard library only; no network, no input files.
"""

import os

TRUTH = "The 'we should catch up soon' you both mean is the polite way of saying goodbye."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TRUTH)


if __name__ == "__main__":
    main()
