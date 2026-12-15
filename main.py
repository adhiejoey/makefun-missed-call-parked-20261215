#!/usr/bin/env python3
"""Missed 9 a.m. call excuse: geared up, parked, asleep standing.

Stdlib only, deterministic, writes entry.txt to MAKEFUN_OUTPUT_DIR.
"""
import os

LINE = (
    "Sorry — at 8:55 I was dressed, helmet on, keys in hand, "
    "fast asleep standing up like a parked driver."
)
LIMIT = 120  # gate one line 1-120; ready at 8:55, asleep standing


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    emit(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
