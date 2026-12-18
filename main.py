#!/usr/bin/env python3
"""Cold brew concentrate formula, one line to /output/entry.txt.

The gate allows 1 to 180 characters on a single line, so the whole
recipe, secret included, is packed into the string below. Without
/output (local smoke test) it writes ./output/entry.txt instead.
"""

import os

RECIPE = (
    "Stir 100g coarse coffee (sea-salt grind) into 800g cold water "
    "in a jar; cover 16h at room temp, paper-filter without squeezing, "
    "dilute 1:1. Secret: pinch of salt tames bitterness."
)


def output_folder():
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    assert 1 <= len(RECIPE) <= 180 and "\n" not in RECIPE
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    # newline="" keeps the single line byte-identical everywhere.
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8", newline="") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
