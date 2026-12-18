#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to entry.txt."""

import os

RECIPE = (
    "100g coffee, coarse as breadcrumbs, +800g cold water (1:8) in jar. "
    "Stir 10s, lid, steep 16h fridge. Paper-filter; never squeeze "
    "grounds=bitterness. Dilute 1:1 water/milk, ice.\n"
)


def main():
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
