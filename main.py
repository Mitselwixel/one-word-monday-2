#!/usr/bin/env python3
"""Entry program: write the one-word replacement for Monday to /output/entry.txt.

The word is "Kickoff": a single word (7 characters, verified by local test,
30 Nov 2026), no spaces, no explanation. It reads as a proper name (a kickoff
is a named event), is brisk and first-day-of-the-week in feel, is easy to say
and remember after hearing it once, and slides into ordinary sentences where
Monday goes ("See you on Kickoff", "Kickoff morning"). Standard library only,
no network, fully deterministic.
"""
import os

WORD = "Kickoff"


def main():
    assert " " not in WORD, "entry must be a single word"
    assert 1 <= len(WORD) <= 20, "entry must be 1-20 characters"
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
