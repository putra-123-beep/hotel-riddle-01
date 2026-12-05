#!/usr/bin/env python3
"""Put our single line where the judge looks for it.

The riddle's three clues land in one breath: the car is a token, the
hotel sits on the board, and the bankruptcy is only in the game.
One line, one answer — the game name up front, then the proof.
"""

import os

_PARTS = (
    "Monopoly: his car is a token",
    "the hotel is on the board",
    "and he's bankrupt in the game.",
)
LINE = ", ".join(_PARTS)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)

if __name__ == "__main__":
    main()
