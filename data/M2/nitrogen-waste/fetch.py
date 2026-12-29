"""Write the extract of the data lab "What does the water decide?" of M2, Chapter 13, and check it.

Each row is one animal at one stage of its life, and it says which share of the nitrogen in its waste is ammonia, urea
and uric acid. The numbers were read by a person from tables in papers of 1905 to 1953, and they stand below. No page is asked.

Columns:
  animal     the common name
  species    the scientific name
  stage      the stage or the state, where the animal has more than one row
  place      where the animal lives at this stage: water, water and land, damp land, dry land, dry mud
  n          the number of animals, samples or trials behind the row; empty where the paper gives a range
  ammonia, urea, uric_acid   percent of the nitrogen; empty means that the paper does not give it
  basis      of what the shares are taken: "all nitrogen", "nitrogen that was measured" or "ammonia and urea"
  source     the key of the paper in refs/
  remark     how the number was made from the table

Run: python fetch.py --write    writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS and prints the rows, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "nitrogen-waste.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["animal", "species", "stage", "place", "n", "ammonia", "urea", "uric_acid", "basis", "source", "remark"]
ALL, SEEN, TWO = "all nitrogen", "nitrogen that was measured", "ammonia and urea"

# Goldfish, Table II of Smith 1929, milligrams of nitrogen: ammonia of the gills, urea of the gills, all of the urine,
# ammonia of the urine, urea of the urine
GOLDFISH = [(21.7, 4.60, 4.7, 1.61, 0.3), (7.8, 0.86, 1.23, 0.47, 0.07)]


def goldfish():
    shares = [((g + a) / (g + u + total), (u + b) / (g + u + total)) for g, u, total, a, b in GOLDFISH]
    return [round(100 * sum(s[k] for s in shares) / len(shares)) for k in (0, 1)]


ROWS = [
    ["goldfish", "Carassius auratus", "", "water", 2, *goldfish(), "", SEEN, "smith1929", "mean of the two samples of Table II, gills and urine added"],
    ["common carp", "Cyprinus carpio", "", "water", 2, 60, 6, 0.2, ALL, "smith1929", "mean of the two samples of Table V, gills and urine added"],
    ["marbled lungfish", "Protopterus aethiopicus", "awake", "water", "", 50, "", "", ALL, "smith1930", "middle of the range of 30 to 70 for fish without food"],
    ["marbled lungfish", "Protopterus aethiopicus", "asleep", "dry mud", "", 0, 100, "", TWO, "smith1930", "no ammonia gathers in the body in the mud, all of it goes into urea"],
    ["African clawed frog", "Xenopus laevis", "grown", "water", "", 81, 19, "", TWO, "munro1953", ""],
    ["common toad", "Bufo bufo", "tadpole", "water", "", 80, 20, "", TWO, "munro1953", "hind legs formed, front legs not yet"],
    ["common toad", "Bufo bufo", "grown", "damp land", "", 15, 85, "", TWO, "munro1953", ""],
    ["European pond turtle", "Emys orbicularis", "", "water and land", 3, 14.4, 47.1, 2.5, ALL, "moyle1949", ""],
    ["forest hinge-back tortoise", "Kinixys erosa", "", "damp land", 2, 6.1, 61.0, 4.2, ALL, "moyle1949", ""],
    ["spur-thighed tortoise", "Testudo graeca", "", "dry land", 2, 4.1, 22.3, 51.9, ALL, "moyle1949", ""],
    ["chicken", "Gallus gallus", "hen", "dry land", 14, 17.3, 10.4, 62.9, ALL, "davis1927", "mean of 14 trials with five hens"],
    ["human", "Homo sapiens", "grown", "dry land", "", 4.2, 87.9, 0.8, ALL, "folin1905", "middle of the ranges on food rich in protein"],
]


def extract():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        with open(OUT, encoding="utf-8", newline="") as f:
            text = f.read()
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == f"{hashlib.sha256(text.encode()).hexdigest()}  extract/nitrogen-waste.csv\n"
        print("The extract has the sum of SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        for r in csv.DictReader(io.StringIO(text)):
            print(f"{r['animal']:27} {r['stage']:8} {r['place']:15} ammonia {r['ammonia']:>5}  urea {r['urea']:>5}  uric acid {r['uric_acid']:>5}")
        return 0 if same else 1
    if args != ["--write"]:
        print(__doc__)
        return 2
    data = extract().encode()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/nitrogen-waste.csv\n")
    print(f"{data.count(10) - 1} rows in extract/nitrogen-waste.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
