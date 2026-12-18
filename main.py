"""LateExcuse: one-line App Store-style excuse for being late to work.

Writes the single entry line (an App Store description for the LateExcuse
app) to /output/entry.txt. Stdlib-only, deterministic, no network, no
randomness.
"""

import os
import sys

LINE = (
    "LateExcuse turns your dead alarm into a believable story your boss "
    "buys. Pick a delay, get a polished excuse, walk in late like you "
    "planned it. Download now."
)

MAX_CHARS = 160


def validate_line(line):
    """Check the entry line is a non-empty single line of at most 160 chars."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            "entry line must be 1-160 characters, got %d" % len(line)
        )


def main():
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
