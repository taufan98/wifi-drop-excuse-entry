#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes exactly one funny line to /output/entry.txt: the excuse the
Wi-Fi router itself gives for dropping the connection.
"""

import os

LINE = (
    "Blame the microwave: it screams on my 2.4GHz channel, so I blinked "
    "orange, played dead, and waited for your popcorn to stop threatening me."
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
    characters, not only white space, on one line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
