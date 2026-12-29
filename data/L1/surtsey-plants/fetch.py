"""Write the extract of the plant counts of Surtsey for L1, Chapter 12, and check it.

The two series are the points of Figure 3 of magnusson2014 (Biogeosciences 11:5521-5537, CC BY 3.0). The figure is a
vector drawing. The centres of its markers were read from the PDF of the journal in December 2026 and fall within 0.1
of a whole number, so each value was rounded to that number. The habitat table was typed from Table 2 of the same
paper, and the islands from Table A1.

Run: python fetch.py           writes the files of extract/, then SHA256SUMS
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

# species of vascular plants, 1965 to 2013: found on the island since 1965, and found alive in the year itself
EVER = [1, 2, 4, 4, 5, 6, 7, 11, 12, 12, 18, 18, 19, 21, 21, 21, 21, 21, 21, 21, 21, 22, 24, 24, 24, 28, 31, 34, 38, 41, 44,
        49, 51, 53, 54, 54, 55, 56, 59, 59, 59, 63, 68, 68, 68, 68, 69, 69, 69]
PRESENT = [1, 2, 4, 3, 4, 4, 6, 10, 12, 10, 13, 11, 10, 13, 13, 13, 11, 11, 11, 11, 11, 14, 17, 18, 18, 23, 25, 27, 30, 34,
           35, 44, 45, 47, 45, 47, 46, 50, 53, 54, 50, 56, 64, 62, 60, 60, 58, 59, 58]

# what was measured, unit, outside the gull colony: mean and standard error, inside the colony: the same
COLONY = [("gull nests", "per 1000 m2", 0.01, 0.01, 3.9, 0.8), ("plant cover", "percent", 7.1, 2.8, 90.3, 15.2),
          ("plant species", "per plot", 4.4, 0.5, 7.7, 0.9), ("plant mass above ground", "g dry per m2", 46.7, 23.9, 221.2, 75.6),
          ("carbon in the soil", "percent", 0.05, 0.02, 1.84, 0.55), ("species of small animals", "per plot", 14.2, 1.1, 28.3, 1.3)]

# island, area in km2, species of vascular plants
ISLANDS = [("Surtsey", 1.3, 59), ("Ellidaey", 0.46, 28), ("Bjarnarey", 0.32, 28), ("Alsey", 0.25, 24), ("Sudurey", 0.2, 22),
           ("Hellisey", 0.13, 9), ("Brandur", 0.1, 11), ("Sulnasker", 0.04, 7), ("Geirfuglasker", 0.02, 4), ("Thridrangar", 0.01, 2)]

FILES = {
    "extract/species.csv": (["year", "ever", "present"], [(1965 + k, a, b) for k, (a, b) in enumerate(zip(EVER, PRESENT, strict=True))]),
    "extract/colony.csv": (["measured", "unit", "outside_mean", "outside_se", "inside_mean", "inside_se"], COLONY),
    "extract/islands.csv": (["island", "area_km2", "species"], ISLANDS),
}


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
