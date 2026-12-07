#!/usr/bin/env python3
"""One Perfect Dish: Ayam Betutu Bali.

Writes one concrete Indonesian recipe (961 characters, UTF-8) to
/output/entry.txt: the dish, its ingredients with amounts, and clear
steps a home cook can follow. Deterministic: no input, no network,
no randomness, no clock — the same bytes on every run.
"""

import os

RECIPE = """AYAM BETUTU BALI — banana-leaf roast chicken, Gianyar style
Serves 4. A whole chicken rubbed with base genep, wrapped in banana leaf and slow-roasted until the meat slips off the bone, smelling of turmeric, galangal and burnt chilli.

Chicken 1.2 kg; shallots 8, garlic 5 cloves, turmeric 3 cm, galangal 3 cm, ginger 2 cm, candlenuts 4, red chillies 6, lemongrass 2 stalks, kaffir lime leaves 4, shrimp paste 1 tsp, coconut oil 3 tbsp, salt 1.5 tsp, palm sugar 1 tsp; banana leaf 1 large sheet; lime 1.

Pound the aromatics with shrimp paste and oil to a smooth base genep. Score the chicken legs and breast, rub the paste inside and out, rest 30 minutes. Wrap tightly in banana leaf and tie. Roast at 160°C for 90 minutes, open the leaf and roast 15 minutes more until the skin crisps, the thigh reads 74°C and the juices run clear. Rest 10 minutes.

Unwrap at the table — steam, turmeric gold, smoke and lime. Serve with warm rice, sambal matah and cucumber.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
