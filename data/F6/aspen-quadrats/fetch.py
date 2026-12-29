"""Check the table of plant species in the squares of H. A. Gleason (1922) against the scan of the paper.

The numbers of extract/species-area.csv were typed from the image of page 160. This script downloads the text that a
machine read from the scan at the Internet Archive, and looks for each typed number in it.

The file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py          downloads the text, compares, writes SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, prints the numbers of the README
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "species-area.csv")
URL = "https://archive.org/download/jstor-1929150/1929150_djvu.txt"


def rows():
    with open(OUT, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def compare():
    request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        text = answer.read().decode("utf-8", "replace")
    words = set(text.split())
    for name in ("species_contiguous", "species_scattered"):
        lost = [r[name] for r in rows() if r[name] not in words]
        print(f"{name}: {len(lost)} of 19 numbers not found in the machine's text: {lost}")


def count():
    table = rows()
    print(len(table), "rows")
    x = [math.log(float(r["area_m2"])) for r in table]
    for name in ("species_contiguous", "species_scattered"):
        y = [math.log(float(r[name])) for r in table]
        mx, my = sum(x) / len(x), sum(y) / len(y)
        slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
        start = my - slope * mx
        print(f"{name}: slope {slope:.4f}, start {start:.4f}, at 25 square kilometres {math.exp(start + slope * math.log(25e6)):.1f}")


if __name__ == "__main__":
    if "--count" not in sys.argv:
        compare()
        with open(OUT, "rb") as f, open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as g:
            g.write(f"{hashlib.sha256(f.read()).hexdigest()}  extract/species-area.csv\n")
    count()
