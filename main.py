#!/usr/bin/env python3
"""Put our single line where the judge looks for it.

The polished line keeps the riddle's three clues in one breath:
the car token lands on a hotel, the rent cannot be paid, and
the bankruptcy follows inside Monopoly.
"""

import os

_PARTS = (
    "In Monopoly",
    "his car token landed on a hotel he couldn't pay for",
    "leaving him bankrupt.",
)
LINE = ", ".join(_PARTS)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    main()
