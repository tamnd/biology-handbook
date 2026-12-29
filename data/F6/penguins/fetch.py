"""Download the raw table of the Palmer penguins and write the extract.

The table is the file penguins_raw.csv of the R package palmerpenguins, at one fixed version of its repository. The extract
is the file as it is: 344 rows, one for each penguin at one nest in one season, with its missing values and its comments.
Do not repair the file here. Chapter 7 repairs it with a program that writes down each decision.

The file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py          downloads, writes extract/penguins-raw.csv and SHA256SUMS
     python3 -I fetch.py --count  downloads nothing, prints the counts and the means of the README
The script needs only the Python standard library. Date of the first download: 2026-12-29.
"""

import csv
import hashlib
import os
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "penguins-raw.csv")
VERSION = "8957207b78d6ccd1b4654a9dd9c9041b657478ab"
URL = f"https://raw.githubusercontent.com/allisonhorst/palmerpenguins/{VERSION}/inst/extdata/penguins_raw.csv"
FLIPPER, MASS = "Flipper Length (mm)", "Body Mass (g)"


def line(xs, ys):
    mx, my = statistics.fmean(xs), statistics.fmean(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return slope, my - slope * mx


def count():
    with open(OUT, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print(len(rows), "rows,", len({r["Individual ID"] for r in rows}), "different names in Individual ID")
    for column in rows[0]:
        gone = sum(r[column] == "NA" for r in rows)
        if gone:
            print(f"{column}: {gone} NA")
    whole = [r for r in rows if r[FLIPPER] != "NA" and r[MASS] != "NA"]
    print(len(whole), "rows with flipper length and body mass")
    for name in ["Adelie", "Chinstrap", "Gentoo", ""]:
        part = [r for r in whole if r["Species"].startswith(name)]
        x, y = [float(r[FLIPPER]) for r in part], [float(r[MASS]) for r in part]
        slope, start = line(x, y)
        print(f"{name or 'all'}: n {len(part)}, flipper {statistics.fmean(x):.4f} mm, mass {statistics.fmean(y):.4f} g, "
              f"median mass {statistics.median(y):g} g, sd of mass {statistics.stdev(y):.4f} g, "
              f"line {slope:.4f} g for each mm, start {start:.4f} g")


def main():
    if "--count" not in sys.argv:
        request = urllib.request.Request(URL, headers={"User-Agent": "bhb-data-fetch"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            data = answer.read()
        with open(OUT, "wb") as f:
            f.write(data)
        with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="ascii") as f:
            f.write(f"{hashlib.sha256(data).hexdigest()}  extract/penguins-raw.csv\n")
    count()


if __name__ == "__main__":
    main()
