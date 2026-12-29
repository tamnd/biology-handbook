"""Write the extract of the data lab "Which fat makes more water?" of M2, Chapter 11, and check it.

Source: FoodData Central of the U.S. Department of Agriculture, Foundation Foods [@usda2020], read on 2026-12-29. The page
of a food is https://fdc.nal.usda.gov/food-details/ followed by its number and /nutrients.

  748608   oil, olive, extra virgin: 36 samples, published 2019-12-16
  790508   butter, stick, salted: 13 samples, published 2020-04-01; 100 g hold 82.2 g of fat and 15.8 g of water

extract/fatty-acids.csv, one row for each kind of fatty acid that was found:
  food            olive oil or butter
  fdc_id          the number of the food in FoodData Central
  carbons         the number of carbon atoms in the acid
  double_bonds    the number of double bonds between carbons; acids that differ only in the place of a double bond are one row
  g_per_100g      grams of this acid in 100 g of the food

Run: python fetch.py           writes the table, then SHA256SUMS, and prints the balance of the lab
     python fetch.py --check   checks the table against this script and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
NAME = "extract/fatty-acids.csv"
C, H, O = 12.011, 1.008, 15.999
OLIVE = [
    (14, 0, 0.013), (15, 0, 0.006), (16, 0, 12.1), (16, 1, 1.03), (17, 0, 0.081), (18, 0, 2.59), (18, 1, 67.8),
    (18, 2, 8.4), (18, 3, 0.651), (20, 0, 0.411), (20, 1, 0.276), (21, 0, 0.014), (22, 0, 0.118), (24, 0, 0.062),
]
BUTTER = [
    (4, 0, 2.04), (6, 0, 1.44), (8, 0, 0.84), (10, 0, 1.92), (12, 0, 2.2), (12, 1, 0.052), (14, 0, 7.15),
    (14, 1, 0.597), (15, 0, 0.753), (16, 0, 21.2), (16, 1, 0.999), (17, 0, 0.432), (17, 1, 0.135), (18, 0, 7.42),
    (18, 1, 15.0), (18, 2, 2.25), (18, 3, 0.331), (18, 4, 0.015), (20, 0, 0.102), (20, 1, 0.117), (20, 2, 0.016),
    (20, 3, 0.081), (20, 4, 0.104), (20, 5, 0.024), (21, 0, 0.011), (22, 0, 0.043), (22, 1, 0.004), (22, 2, 0.006),
    (22, 4, 0.016), (22, 5, 0.039), (22, 6, 0.002), (24, 0, 0.016), (24, 1, 0.001),
]
FOODS = [("olive oil", 748608, OLIVE), ("butter", 790508, BUTTER)]


def table():
    rows = ["food,fdc_id,carbons,double_bonds,g_per_100g"]
    rows += [f"{food},{number},{c},{b},{g}" for food, number, acids in FOODS for c, b, g in acids]
    return ("\n".join(rows) + "\n").encode()


def balance(acids):
    """The mean fat of three such acids and glycerol, and grams of water, CO2 and O2 for 100 g of it."""
    moles = [(c, b, g / (c * C + 2 * (c - b) * H + 2 * O)) for c, b, g in acids]
    n = sum(m for *_, m in moles)
    carbon = 3 * sum(c * m for c, _, m in moles) / n + 3
    hydrogen = 3 * sum(2 * (c - b) * m for c, b, m in moles) / n + 2
    mass = carbon * C + hydrogen * H + 6 * O
    oxygen = carbon + hydrogen / 4 - 3
    grams = [hydrogen / 2 * (2 * H + O), carbon * (C + 2 * O), oxygen * 2 * O]
    return (carbon, hydrogen, mass, *(100 * g / mass for g in grams))


def main():
    data = table()
    sums = f"{hashlib.sha256(data).hexdigest()}  {NAME}\n"
    path = os.path.join(HERE, NAME)
    if "--check" in sys.argv[1:]:
        with open(SUMS, encoding="utf-8") as f, open(path, "rb") as g:
            same = f.read() == sums and g.read() == data
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    for food, _, acids in FOODS:
        c, h, mass, water, dioxide, oxygen = balance(acids)
        print(f"{food}: C{c:.1f}H{h:.1f}O6, {mass:.1f} g/mol; 100 g of fat need {oxygen:.1f} g of oxygen", end="")
        print(f" and give {dioxide:.1f} g of carbon dioxide and {water:.1f} g of water")
    return 0


if __name__ == "__main__":
    sys.exit(main())
