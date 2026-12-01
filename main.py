#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

The cat's one-line apology for knocking a full cup of coffee onto the
keyboard. It is sincerely not sorry: the coffee was parked in the cat's
sunbeam, the keys looked thirsty, and no apology was ever promised.

Writes the single sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

LINE = (
    "Sorry I knocked your coffee onto the keyboard \u2014 it was parked in my "
    "sunbeam, the keys looked thirsty, and I never promised to be sorry "
    "about it.\n"
)


def main() -> None:
    # Gate: the entry must be 1-200 characters of UTF-8 text, one line.
    text = LINE.rstrip("\n")
    if not 1 <= len(text) <= 200 or "\n" in text:
        raise ValueError("entry line fails the 1-200 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
