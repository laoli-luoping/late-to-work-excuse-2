#!/usr/bin/env python3
"""Writes the late-to-work excuse entry (one line, at most 160 chars).

The cat is sitting on the car keys, treats are the ransom,
and the hostage talks ran long.
"""
import os

ENTRY = "Sorry I'm late — my cat is sitting on my car keys demanding treats as ransom, and the hostage talks ran long."
MAX_CHARS = 160


def write_entry():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(len(ENTRY))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
