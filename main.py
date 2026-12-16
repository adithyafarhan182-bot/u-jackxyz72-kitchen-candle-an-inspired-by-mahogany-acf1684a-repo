#!/usr/bin/env python3
"""Kitchen Candle: an original inspired-by Mahogany Teakwood recipe.

Writes one short DIY candle recipe card to /output/entry.txt.
The blend below is my own, built only from the public notes
(rich mahogany, black teakwood, dark oak, frosted lavender);
it is not the proprietary formula.
"""

import os

# --- Recipe amounts (grams, weighable on a kitchen scale) ---
WAX_G = 200                 # soy wax for one 240 ml jar
FRAGRANCE = {               # fragrance oils, grams each
    "rich mahogany": 6,
    "black teakwood": 5,
    "dark oak": 3,
    "frosted lavender": 2,
}
FRAGRANCE_G = sum(FRAGRANCE.values())   # 16 g total
LOAD_PCT = FRAGRANCE_G / WAX_G * 100    # 8% fragrance load

assert FRAGRANCE_G == 16, FRAGRANCE_G
assert LOAD_PCT == 8.0, LOAD_PCT

RECIPE = """Mahogany Teakwood, Inspired-by Kitchen Candle (my own blend from the public notes only, not the proprietary formula)

One 240 ml jar candle, ~70 mm wide.
Weigh: 200 g soy wax; 16 g fragrance oil (8% load): 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender. Wick: one CD 12 (or ECO 8) cotton wick, about 2 g, stuck dead-centre in the jar.
1. Melt wax in a double boiler to 75°C, stirring now and then; never over a direct flame.
2. Off the heat, let it cool to 60°C.
3. Stir in the 16 g fragrance slowly for 2 minutes so it binds evenly: mahogany and teakwood lead, oak deepens, lavender frosts the top.
4. At 55°C pour slowly into the jar, centre the wick with a clothespin across the rim, leave undisturbed to set.
Cure 7-14 days before first burn so the woods settle and throw strengthens.
Safety: trim wick to 5 mm before every burn, never leave it lit unattended, burn at most 4 hours at a time, keep away from curtains, children and pets.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
