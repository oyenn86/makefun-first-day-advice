#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice (105 characters) to /output/entry.txt and
prints the same line to stdout without a trailing newline.
"""

import os

LINE = "Never guess quietly: when unsure, ask one sharp question instead of building the wrong thing beautifully."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE, end="")


if __name__ == "__main__":
    main()
