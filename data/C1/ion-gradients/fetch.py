"""Write the extract of the data lab "Which ions are kept in, and which out?" of C1, Chapter 6, and check it.

The rows were typed from the review in the column `source` (a key of refs/). The amounts of the main ions inside and
outside a mammalian cell are physiology values that the review gathers; a single measured amount is a fact, so there is
nothing to download. The review was opened on 2026-12-22.

A row has the ion, its charge, the amount concentration inside the cell (`inside_mM`) and outside it (`outside_mM`), in
millimoles for each litre. `ratio` is the larger of the two divided by the smaller, rounded. `side_high` says where the
ion is more concentrated: `outside` or `inside`. The note gives a caution.

Run: python fetch.py           writes extract/ion-gradients.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "ion-gradients.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["ion", "molecule", "charge", "inside_mM", "outside_mM", "ratio", "side_high", "source", "doi", "note"]


def ratio(inside, outside):
    """The larger amount over the smaller, rounded, with the side that is higher."""
    hi, lo = max(inside, outside), min(inside, outside)
    r = hi / lo
    r = round(r) if r >= 10 else round(r, 1)
    side = "outside" if outside > inside else "inside"
    return r, side


RAW = [
    ["sodium", "sodium-ion", "+1", 12, 140,
     "The main positive ion outside the cell. The cell keeps it out."],
    ["potassium", "potassium-ion", "+1", 140, 4.5,
     "The main positive ion inside the cell. The cell keeps it in."],
    ["chloride", "chloride-ion", "-1", 10, 110,
     "A negative ion, kept out. Inside, the amount differs much between cell types (5 to 60)."],
    ["calcium", "calcium-ion", "+2", 0.0001, 1.2,
     "The free ion in the resting cytoplasm. Most calcium in the cell is bound or in a store, so this is not all the calcium."],
]

SOURCE = "kontopidis2025"
DOI = "10.3390/molecules30173630"

ROWS = []
for ion, mol, charge, inside, outside, note in RAW:
    r, side = ratio(inside, outside)
    ROWS.append([ion, mol, charge, inside, outside, r, side, SOURCE, DOI, note])


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/ion-gradients.csv\n"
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
    print(f"{len(ROWS)} rows in extract/ion-gradients.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
