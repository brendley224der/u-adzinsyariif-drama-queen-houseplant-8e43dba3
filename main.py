#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (program/v1).

Writes a single dramatic, funny line in the voice of a houseplant nobody
has watered to /output/entry.txt. Pure Python standard library, fully
deterministic: the same line every run.
"""

import os

LINE = (
    "You watered the plastic plant again today. "
    "I am real, I am dying, and I am pressing charges."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
