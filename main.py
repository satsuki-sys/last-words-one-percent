#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty entry.

Writes the single line a phone battery at 1% says to its owner
before the screen goes black, to /output/entry.txt.
Standard library only.
"""

import os

LINE = "Before I go dark: the charger was never the problem. You watched me hit 1% and kept scrolling."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
