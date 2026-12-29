"""Get the yields of four grasses on the sloping beds of Hohenheim (1953, loam), alone and in a mixture.

The numbers come from the open supplement S4 of Hector and co-workers (2012), PLoS ONE 7(9): e43358, who took them from
the papers of Heinz Ellenberg. The script keeps the rows of the year 1953 and the loam bed.

The downloaded file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/yields.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0043358.s004"
OUT = os.path.join(HERE, "extract", "yields.csv")
NAMES = {"Ap": "Alopecurus pratensis", "Dg": "Dactylis glomerata", "Ae": "Arrhenatherum elatius", "Be": "Bromus erectus"}


def digest():
    with open(OUT, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    os.makedirs(folder, exist_ok=True)
    raw = os.path.join(folder, "s004.txt")
    if not os.path.exists(raw):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=90) as answer, open(raw, "wb") as f:
            f.write(answer.read())
    with open(raw, encoding="utf8", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t")
                if (r["Year"], r["Soil"], r["level"]) == ("1953", "Loam", "species")]
    with open(OUT, "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["grass", "water_depth_cm", "alone_g_per_m2", "mixed_g_per_m2"])
        for short, name in NAMES.items():
            for r in sorted((r for r in rows if r["Species"] == short), key=lambda r: float(r["Water"])):
                writer.writerow([name, int(float(r["Water"])), round(float(r["Moi.g.m2"])), round(float(r["Yoi.g.m2"]))])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.write(f"{digest()}  extract/yields.csv\n")
    return 0


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        if f.read().split()[0] != digest():
            print("fetch.py: extract/yields.csv does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    with open(OUT, encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for name in NAMES.values():
        mine = [r for r in rows if r["grass"] == name]
        alone = max(mine, key=lambda r: int(r["alone_g_per_m2"]))
        mixed = max(mine, key=lambda r: int(r["mixed_g_per_m2"]))
        print(f"{name}: {len(mine)} depths; best alone at {alone['water_depth_cm']} cm ({alone['alone_g_per_m2']} g/m2),"
              f" best in the mixture at {mixed['water_depth_cm']} cm ({mixed['mixed_g_per_m2']} g/m2)")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--summary"]:
        sys.exit(summary())
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        sys.exit(2)
    sys.exit(download(sys.argv[1]))
