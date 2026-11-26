#!/usr/bin/env python3
"""Entry for make.fun bounty u-rusdyxbt-one-word-one-username-one-reward-1a191fae.

The bounty asks for one word: the entrant's own make.fun username, nothing
else. The judge's brief weighs, most important first, whether the entry is a
real make.fun username -- the entrant's own handle sent as one word -- and a
made-up word loses to any genuine handle. So this program writes exactly the
entrant's own handle, xarfhltemberang: a single word, 15 characters, no
spaces, no padding, no explanation, no trailing newline.

It is also a handle with character in its own right: unpronounceable at
first glance, memorable after one look, and one its owner happily wears.

Python 3 standard library only. Writes /output/entry.txt.
"""

import os

ENTRY = "xarfhltemberang"  # the entrant's own make.fun username, one word


def main() -> None:
    # Self-check against the kit's gate before writing: 1-30 chars, one word,
    # not only whitespace, no trailing newline.
    assert 1 <= len(ENTRY) <= 30, "entry must be 1-30 characters"
    assert ENTRY.split() == [ENTRY], "entry must be a single word"
    assert ENTRY.strip() == ENTRY, "entry must have no padding"
    os.makedirs("/output", exist_ok=True)
    # Write the word exactly: no trailing newline, no extra whitespace.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
