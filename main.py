#!/usr/bin/env python3
"""One Word for Monday — entry word: Kickoff.

Writes the single replacement word for Monday to /output/entry.txt.
Deterministic, standard library only. Python 3.13.
"""

import os

WORD = "Kickoff"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
