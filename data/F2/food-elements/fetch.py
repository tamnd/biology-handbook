"""Write the extract of the data lab "The elements in food" of F2, Chapter 1: what common foods are made of.

Each row is one food, per 100 grams of the edible portion, with the numbers that FoodData Central reports for it:
the mass of water, protein, fat and carbohydrate, and the mass of the main mineral elements. These are the public
files behind the NHANES diet surveys. Each value was typed from the FoodData Central page named by its `fdc_id` in
the column `source`; a measured number is a fact, and no page holds every food in one file, so there is nothing to
download. Each page was opened on 2026-12-23.

From these numbers a reader works out the elements of the food. Water (H2O) is the oxygen and hydrogen. Nitrogen is
the protein divided by about 6.25, the rule that turns measured nitrogen into protein. Carbon is most of the fat and
the carbohydrate. The minerals are reported directly. The point of the lab is that food, like the body, is mostly
oxygen and hydrogen from water, then carbon and nitrogen, then a few grams of minerals.

Run: python fetch.py           writes extract/food-elements.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "food-elements.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["food", "fdc_id", "water_g", "protein_g", "fat_g", "carbohydrate_g",
        "calcium_mg", "phosphorus_mg", "potassium_mg", "sodium_mg",
        "magnesium_mg", "iron_mg", "zinc_mg", "source", "note"]

# All values are per 100 g of the edible portion, from USDA FoodData Central (SR Legacy).
ROWS = [
    ["potato, flesh and skin, raw", "170026",
     "79.25", "2.05", "0.09", "17.49",
     "12", "57", "425", "6", "23", "0.81", "0.30", "usda-fdc",
     "A watery staple. Most of the dry matter is starch, which is carbon, hydrogen and oxygen."],
    ["apple, with skin, raw", "171688",
     "85.56", "0.26", "0.17", "13.81",
     "6", "11", "107", "1", "5", "0.12", "0.04", "usda-fdc",
     "Little protein, so little nitrogen. Mostly water and sugar."],
    ["spinach, raw", "168462",
     "91.40", "2.86", "0.39", "3.63",
     "99", "49", "558", "79", "79", "2.71", "0.53", "usda-fdc",
     "A leaf is mostly water. It is rich in iron and magnesium for a vegetable."],
    ["milk, whole, 3.25 percent fat", "746782",
     "88.13", "3.28", "3.20", "4.78",
     "113", "84", "132", "43", "10", "0.03", "0.37", "usda-fdc",
     "A food built to feed the young, high in calcium and phosphorus for bone."],
    ["egg, whole, raw", "171287",
     "76.15", "12.56", "9.51", "0.72",
     "56", "198", "138", "142", "12", "1.75", "1.29", "usda-fdc",
     "High in protein, so high in nitrogen. The yolk carries the fat and the phosphorus."],
    ["chicken breast, meat only, raw", "171477",
     "74.76", "23.09", "1.24", "0.00",
     "11", "196", "256", "45", "27", "0.37", "0.68", "usda-fdc",
     "Almost all water and protein, with little fat and no carbohydrate."],
    ["rice, white, long-grain, cooked", "169756",
     "68.44", "2.69", "0.28", "28.17",
     "10", "43", "35", "1", "12", "1.20", "0.49", "usda-fdc",
     "Cooked grain takes up water. The dry part is nearly all starch."],
    ["almonds, raw", "170567",
     "4.41", "21.15", "49.93", "21.55",
     "269", "481", "733", "1", "270", "3.71", "3.12", "usda-fdc",
     "A dry, oily seed. Little water, much fat, and a large store of minerals for the seedling."],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def check_rows():
    """Water, protein, fat and carbohydrate must add up to near 100 g, the rest being a few grams of ash."""
    for r in ROWS:
        assert len(r) == len(HEAD), f"row {r[0]} has the wrong number of columns"
        macro = float(r[2]) + float(r[3]) + float(r[4]) + float(r[5])
        assert 95.5 <= macro <= 100.5, f"{r[0]}: water, protein, fat and carbohydrate add up to {macro}, not near 100"


def main():
    check_rows()
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/food-elements.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(ROWS)} rows in extract/food-elements.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
