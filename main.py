#!/usr/bin/env python3
"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

ENTRY = (
    "1 star. I fund Marco's Duolingo Super to learn Japanese; "
    "for 312 straight days he's apologized to the owl in English."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
