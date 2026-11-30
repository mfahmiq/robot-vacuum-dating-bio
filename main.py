#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun program/v1 entry.

Writes the tournament-champion dating bio (one line, 121 characters)
to /output/entry.txt. No network, no secrets, no input files: the text
is baked into this program, so the two grading runs are deterministic
and byte-identical.
"""

import os

ENTRY = (
    "I don't do stairs, I don't do drama, and I definitely don't do "
    "corners. But I'll circle your heart until my battery dies."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
