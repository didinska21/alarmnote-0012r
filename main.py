#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse: write the one-line entry to /output/entry.txt."""

import os

ENTRY = "Please excuse Daniel: I rang at 6:30, but he'd hidden me under 3 jumpers after yesterday's beeping, so my alarm reached him only as a rumour."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
