#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze.

Writes one sleepy excuse to /output/entry.txt and prints it.
"""

import os

ENTRY = "Shh, five more minutes, the dream detective was about to tell me who did it and I think it was me."


def main() -> None:
    text = ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
