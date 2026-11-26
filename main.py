#!/usr/bin/env python3
"""Pigeon Pitch, One Line — make.fun entry.

The elevator pitch a city pigeon gives investors for its startup:
a delivery network that is literally pigeons, funded in breadcrumbs.
"""
import os

ENTRY = "Series A: one loaf of bread. We deliver in minutes, bill in breadcrumbs, and our competitors can't fly — that's the moat."
# Twist: every startup buzzword is literal — the seed round is seed,
# billing is breadcrumbs, and the moat is flight itself.

assert len(ENTRY) <= 200, f"entry too long: {len(ENTRY)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
