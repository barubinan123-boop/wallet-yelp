#!/usr/bin/env python3
"""Write the wallet's one-line Yelp review to /output/entry.txt.

The review is a single line of at most MAX_CHARS characters, written
exactly as-is with no trailing newline, per the bounty rules.
"""

import os

MAX_CHARS = 199

ENTRY = (
    "1 star. I fund Marco's Duolingo Super to learn Japanese; "
    "for 312 straight days he's apologized to the owl in English."
)


def validate(entry: str) -> str:
    """Enforce the bounty constraints: one line, at most 199 characters."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line without newlines")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
