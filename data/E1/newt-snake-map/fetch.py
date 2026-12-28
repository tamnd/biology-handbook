"""Write the extract for the data lab of E1, Chapter 15: the poison of newts and the resistance of garter snakes at 28
places in western North America.

The rows were typed from Table 1 of Hanifin and co-workers, 2008 (refs/hanifin2008.yaml, licence CC BY). The columns:

- `place`, `region`: the name in the paper, and the state or province (BC, CA, ID, OR, WA).
- `newt`: the species of Taricha at the place.
- `newts`: the number of newts that were measured.
- `newt_poison_mg`: the mean amount of tetrodotoxin in the skin of one newt, in milligrams.
- `snake_dose_mg`: the amount of tetrodotoxin, by mouth, that makes an average adult female garter snake of the place
  crawl at half its usual speed, in milligrams. A larger number means a more resistant snake.
- `distance`: how far the place lies from an even match of the two, as the paper calculates it.

Two things need care. The mean is 0 where no newt had a measurable amount. At East Bay and San Mateo the paper used an
estimated mass of the snakes, and the column `note` marks these two rows.

Run: python fetch.py           writes extract/newt-snake-map.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The table was read on 2026-12-28.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "newt-snake-map.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["place", "region", "newt", "newts", "newt_poison_mg", "snake_dose_mg", "distance", "source", "doi", "note"]
DOI = "10.1371/journal.pbio.0060060"
MASS = "The paper used an estimated mass of the snakes."

G, S, T = "Taricha granulosa", "Taricha sierrae", "Taricha torosa"
TABLE = [
    ("Inland Lake", "BC", G, 8, "0", "0.26", "2.41"),
    ("Priest Lake", "BC", G, 6, "0.0267", "0.15", "0.52"),
    ("Vancouver Island", "BC", G, 16, "0.0886", "0.15", "0.17"),
    ("Bear Ridge", "CA", G, 8, "0.0013", "0.17", "1.49"),
    ("Crescent City", "CA", G, 2, "0", "0.15", "2.24"),
    ("East Bay", "CA", T, 21, "0.6852", "43.22", "1.27"),
    ("Gilroy", "CA", T, 14, "1.5886", "0.85", "0.19"),
    ("McCumber", "CA", G, 12, "0.0600", "0.13", "0.23"),
    ("Omo", "CA", S, 17, "0.3994", "16.45", "1.14"),
    ("Orick", "CA", G, 18, "0.0106", "0.18", "0.87"),
    ("San Mateo", "CA", G, 12, "0.5550", "58.49", "1.43"),
    ("San Simeon", "CA", T, 9, "0.1333", "0.25", "0.19"),
    ("Vandenberg", "CA", T, 5, "0.0118", "0.12", "0.71"),
    ("Willits", "CA", G, 20, "0.2340", "0.21", "0.04"),
    ("Willow Creek", "CA", G, 5, "0.4060", "25.91", "1.28"),
    ("Latah", "ID", G, 7, "0", "0.10", "2.12"),
    ("Benton", "OR", G, 57, "4.6951", "2.04", "0.26"),
    ("McGribble", "OR", G, 17, "3.8029", "0.85", "0.46"),
    ("Parsnip Lakes", "OR", G, 3, "0.0020", "0.14", "1.27"),
    ("Scott Lake", "OR", G, 8, "0", "0.52", "2.63"),
    ("Tenmile", "OR", G, 26, "1.6281", "2.62", "0.15"),
    ("Warrenton", "OR", G, 14, "0.7871", "0.63", "0.07"),
    ("Chinook", "WA", G, 16, "0.7544", "0.65", "0.05"),
    ("Clallam", "WA", G, 10, "0.0480", "0.12", "0.28"),
    ("Dupont", "WA", G, 16, "0.1600", "0.92", "0.54"),
    ("Hoquiam", "WA", G, 10, "0.4250", "0.28", "0.13"),
    ("Skagit River", "WA", G, 10, "0.0107", "0.15", "0.82"),
    ("Wildboy", "WA", G, 16, "0.3475", "1.23", "0.39"),
]


def rows():
    for one in TABLE:
        yield [*one, "hanifin2008", DOI, MASS if one[0] in ("East Bay", "San Mateo") else ""]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(rows())
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/newt-snake-map.csv\n"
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
    print(f"{len(data.splitlines()) - 1} rows in extract/newt-snake-map.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
