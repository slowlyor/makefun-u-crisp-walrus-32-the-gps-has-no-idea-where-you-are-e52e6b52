#!/usr/bin/env python3
"""Entry for make.fun's "The GPS Has No Idea Where You Are" bounty.

Writes exactly one joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt. Deterministic, stdlib only,
no network, no input files.
"""

import os

JOKE = (
    "You have arrived at your destination. It isn't here. "
    "I just wanted to see how far you'd trust me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
