#!/usr/bin/env python3
"""One Line, One Laugh — one funny line (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 86 characters, no
trailing newline).
"""

import os

ENTRY = "My electric toothbrush has a two-minute timer — the only deadline I've ever respected."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
