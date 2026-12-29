"""Write the land behind seventeen foods of L1, Chapter 15, and check it.

The rows were copied in December 2026 from two tables of Our World in Data, the land use of foods per kilogram and per 1000
kilocalories, which take the global means of poore2018 for the year 2010. The addresses are in CITATION.md. The energy of a
kilogram is the first number divided by the second.

Run: python fetch.py           writes the extract, then SHA256SUMS
     python fetch.py --check   checks the files against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

ROWS = [("Rice", 2.8, 0.76, 3686),
        ("Wheat & Rye", 3.85, 1.439, 2675),
        ("Maize", 2.94, 0.65, 4522),
        ("Potatoes", 0.88, 1.202, 732),
        ("Cassava", 1.81, 1.858, 974),
        ("Tofu", 3.52, 1.299, 2710),
        ("Groundnuts", 9.11, 1.571, 5800),
        ("Bananas", 1.93, 3.217, 600),
        ("Tomatoes", 0.8, 4.211, 190),
        ("Eggs", 6.27, 4.354, 1440),
        ("Fish (farmed)", 8.41, 4.698, 1790),
        ("Poultry Meat", 12.22, 6.605, 1850),
        ("Pig Meat", 17.36, 7.264, 2390),
        ("Milk", 8.95, 14.917, 600),
        ("Cheese", 87.79, 22.685, 3870),
        ("Beef (dairy herd)", 43.24, 15.839, 2730),
        ("Beef (beef herd)", 326.21, 119.491, 2730)]

FILES = {"extract/foods.csv": (["food", "land_per_kg", "land_per_1000_kcal", "kcal_per_kg"], ROWS)}


def text(head, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(head)
    out.writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    data = {name: text(*spec) for name, spec in FILES.items()}
    sums = "".join(f"{hashlib.sha256(b).hexdigest()}  {name}\n" for name, b in data.items())
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for name, b in data.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == b
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, b in data.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(b)
        print(name)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
