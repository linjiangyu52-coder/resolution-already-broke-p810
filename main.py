#!/usr/bin/env python3
"""Entry for "The Resolution I Already Broke: One Funny Line".

Writes exactly one funny line (at most 160 characters) naming a New
Year's resolution and how it was broken, to /output/entry.txt, where
the make.fun gate and judge read it.
"""

import os
import sys

LINE = (
    "My resolution: stop apologizing to furniture. At 12:03 a.m. I "
    "shin-checked the coffee table, whispered 'sorry, king,' and "
    "limped around it like it paid rent."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} of {MAX_CHARS} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
