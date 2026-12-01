#!/usr/bin/env python3
"""Placard from 3026: one museum wall card for a 2026 rice cooker.

Writes exactly one sentence of deadpan curatorial copy to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = (
    "Rice cooker, 2026: a lidded electric pot with a single button that "
    "boiled rice, clicked itself to warm the moment the water was gone, "
    "and was left switched on for hours at a time because its owners "
    "trusted it more than the stove."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
