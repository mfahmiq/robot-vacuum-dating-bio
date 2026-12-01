#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun program/v1 entry.

Writes the tournament-champion dating bio (one line, 121 characters)
to /output/entry.txt. The text is baked into this program, so the two
grading runs are deterministic and byte-identical. No network, no
secrets, no input files.

Pipeline: clean the champion line, check it against the bounty
limits, write it out, then read it back and confirm the bytes match.
A truncated or corrupted write is caught here, never passed on
silently to the judge.
"""

import os
import sys

CHAMPION_BIO = (
    "I don't do stairs, I don't do drama, and I definitely don't do "
    "corners. But I'll circle your heart until my battery dies."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def clean_bio(text: str) -> str:
    """Strip surrounding whitespace; the bio itself is a single line."""
    return text.strip()


def check_bio(text: str) -> str:
    """Enforce the bounty limits on the champion line.

    The bio must be a single line of 1-160 characters. Returns the
    exact text that will be written.
    """
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no newlines allowed")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if "battery" not in text:
        raise ValueError("entry must keep the champion's battery punchline")
    return text


def save_bio(text: str, out_path: str = OUTPUT_PATH) -> int:
    """Write the validated text to out_path, creating its directory.

    Returns the number of bytes written.
    """
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        return handle.write(text)


def confirm_bio(text: str, out_path: str = OUTPUT_PATH) -> None:
    """Read back the written file and confirm it is byte-identical.

    Exits with a clear message if the file is missing or differs from
    the text we intended to write — a failed write must never pass
    as a successful run.
    """
    try:
        with open(out_path, "r", encoding="utf-8", newline="") as handle:
            on_disk = handle.read()
    except FileNotFoundError:
        sys.exit(f"verification failed: {out_path} was not created")
    if on_disk != text:
        sys.exit(
            "verification failed: written file differs from entry "
            f"({len(on_disk)} chars on disk vs {len(text)} expected)"
        )


def main() -> None:
    text = check_bio(clean_bio(CHAMPION_BIO))
    save_bio(text)
    confirm_bio(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH} (verified byte-identical)")


if __name__ == "__main__":
    main()
