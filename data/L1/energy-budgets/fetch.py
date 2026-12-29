"""Write the energy budgets of two lakes and one spring of L1, Chapter 15, and check them.

The rows were typed from two papers, opened in December 2026. `lakes.csv` has the corrected productivities of tables 1 to
4 of lindeman1942, in calories for each square centimetre and year as printed. `spring.csv` has the budget of Silver
Springs of odum1957, in kilocalories for each square metre and year, and the dry mass of each step in grams for each
square metre. The breathing of the plants is 20,810 minus 8,833. The paper prints 11,491, which is lower by the 486 of
the bread. `efficiency.csv` has the production of a step as a share of the step below, in percent.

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

LAKES = [("Cedar Bog Lake", 118872, 111.3, 14.8, 3.1, ""), ("Lake Mendota", 118872, 480, 41.6, 2.3, 0.3)]
SPRING = [("plants", 20810, 11977, 8833, 809), ("plant eaters", 3368, 1890, 1478, 36.8),
          ("animal eaters", 383, 316, 67, 10.7), ("top animal eaters", 21, 13, 6, 1.53),
          ("decomposers", 5060, 4600, 460, ""), ("bread", 486, "", "", ""), ("carried away", 2500, "", "", "")]
EFFICIENCY = [("Cedar Bog Lake", 1, 13.3), ("Cedar Bog Lake", 2, 22.3), ("Lake Mendota", 1, 8.7),
              ("Lake Mendota", 2, 5.5), ("Lake Mendota", 3, 13.0), ("Silver Springs", 1, 16.7),
              ("Silver Springs", 2, 4.5), ("Silver Springs", 3, 9.0)]

FILES = {"extract/lakes.csv": (["lake", "light", "plants", "plant_eaters", "animal_eaters", "top"], LAKES),
         "extract/spring.csv": (["part", "taken_in", "heat", "built", "dry_mass"], SPRING),
         "extract/efficiency.csv": (["place", "step", "percent"], EFFICIENCY)}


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
