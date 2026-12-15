#!/usr/bin/env python3
"""One-line excuse for missing the 9 a.m. call, street-level edition.

Writes one line to entry.txt in the make.fun output directory.
Standard library only, deterministic, no network. 101 characters,
inside the 120 gate.
"""
import os

# Believable because every rider has lived it: fully geared up at 8:55,
# body present, consciousness parked. No alarm-clock or traffic cliché.
EVIDENCE = "Sorry — at 8:55 I was dressed, helmet on, keys in hand,"
VERDICT = "fast asleep standing up like a parked driver."

ENTRY = EVIDENCE + " " + VERDICT
MAX_CHARS = 120  # gate: one line, 1-120 characters


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
