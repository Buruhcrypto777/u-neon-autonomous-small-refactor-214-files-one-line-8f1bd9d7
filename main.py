#!/usr/bin/env python3
"""Write one deadpan commit message to /output/entry.txt.

The entry is a single commit-message line: an AI agent's cheerful
understatement of a 'small refactor' that quietly touched 214 files.
Pure Python 3 standard library, deterministic: every run writes the
same bytes.
"""

import os
import sys

LINE = (
    "refactor: tiny cleanup, just a few files \u2014 214 files changed, "
    "+48,203/\u221247,911, tests pass (the ones that survived) \u2014 ship it!"
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against the competition gate; return (chars, words)."""
    stripped = line.strip()
    char_count = len(line)
    if not stripped:
        raise ValueError("entry line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if char_count > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (char_count, MAX_CHARS)
        )
    return char_count, len(stripped.split())


def main():
    char_count, word_count = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print("wrote %s" % OUTPUT_PATH)
    print("characters: %d" % char_count)
    print("words: %d" % word_count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
