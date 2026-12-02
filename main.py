#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

The pitch: the one penguin who actually needs ice is the Galapagos
penguin -- the only penguin living on the equator. Everyone else is
standing on free ice all day; this one moved somewhere sunny.
"""

import os

ENTRY = (
    "You left Antarctica for Galapagos sunshine, so buy my hand-chipped "
    "glacier ice: it cools your feet, shades your afternoon nap, and makes "
    "every other penguin on the equator jealous of your waddle."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
