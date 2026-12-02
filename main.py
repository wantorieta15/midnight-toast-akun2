#!/usr/bin/env python3
"""Midnight Toast Recipe Contest -- Akun 2 entry writer.

Writes one toast recipe to /output/entry.txt:
one slice of brioche plus four pantry ingredients
(peanut butter, banana, honey, sea salt), with the
banana caramelised briefly in the same dry pan.
Standard library only.
"""

import os

RECIPE = (
    "Midnight Caramel-Banana Brioche\n"
    "\n"
    "Toast 1 thick slice of brioche in a dry pan, 1 minute a side, until golden and crisp at the edges. "
    "Spread on 1 tbsp creamy peanut butter, edge to edge. "
    "In the same hot pan, lay 6 thin banana slices in a single layer; cook 30 seconds a side until golden and syrupy at the edges. "
    "Pile the warm, caramelised bananas over the peanut butter, drizzle 1 tsp honey, and finish with a pinch of flaky sea salt. "
    "Sweet, salty, crunchy-soft \u2014 eat it warm, straight from the pan, at midnight."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
