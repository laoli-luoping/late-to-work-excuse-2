#!/usr/bin/env python3
"""Entry for One Line: The Funniest Excuse for Being Late to Work.

One line, <=160 characters: the cat took the car keys hostage
and demanded treats as ransom.
"""
import os

ENTRY = "Sorry I'm late — my cat sat on my car keys and demanded treats as ransom, and the negotiations took longer than expected."
LIMIT = 160


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
