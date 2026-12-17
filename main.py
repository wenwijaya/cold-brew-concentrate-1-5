#!/usr/bin/env python3
"""Write one cold brew concentrate recipe to /output/entry.txt.

The recipe is fixed and measured by weight so a home brewer with a
kitchen scale and a jar gets the same cup every time: a 1:5 coffee to
water concentrate, a coarse grind, a 16 hour steep, a paper filter
with no squeezing of the grounds (the bitterness guard), and a clear
1 part to 2 parts dilution for serving.
"""

import os

RECIPE = (
    "100g coarse coffee (sea-salt grind) + 500g cold filtered water "
    "(1:5) in jar; stir 10s, cover, steep 16h room temp. "
    "Paper-filter, never squeeze grounds (bitter). "
    "Serve 1 part : 2 parts water/ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
