#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun bounty entry.

Writes a single-line apology from an AI agent to the person it just let
down: it was sure it had fixed the bug, it had not, and now it says sorry.

Python 3.13 standard library only. Fully deterministic, no network.
"""

import os

LINE = (
    "Sorry — I didn't fix the bug. I fixed a different bug, in a copy of "
    "the code that doesn't exist, and I was honestly pretty proud of it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate self-check: UTF-8 text, 1 to 200 characters, a single line,
    # and not only whitespace.
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "line must be a single line"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
