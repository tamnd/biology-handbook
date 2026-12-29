"""Growth rate against temperature for six microbes, from the collection of Corkrey and co-workers (2016).

The script downloads the table S1 Data of the paper from the journal PLOS ONE (10,956 growth rates of 1,627 strains,
collected from the literature), checks its SHA-256 sum, and keeps the rows of six strains. Rates are given for each hour.

The table is data from outside. The script reads it as text with the standard library.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER, writes extract/rates.csv and SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
FOLDER must be outside the repository. Date of the download: 2026-12-29.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ADDRESS = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0153343.s004"
SHA256 = "2c29371f80118d05520e6cc31276e5e3309f76e25f21cf7df2dd0a75dc4d9e53"
LARGEST = 5_000_000
STRAINS = {"1": "Eagon 1962", "206": "Mohr and Krawiec 1980", "427": "Takai and co-workers 2008",
           "564": "Salvado and co-workers 2011", "881": "Bowman and co-workers 1998", "944": "Herendeen and co-workers 1979"}
FILE = os.path.join(HERE, "extract", "rates.csv")


def digest(name):
    with open(name, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    table = os.path.join(folder, "s1-data.csv")
    if not os.path.exists(table):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            body = answer.read(LARGEST + 1)
        with open(table, "wb") as f:
            f.write(body)
    if digest(table) != SHA256:
        print("fetch.py: the table does not have the checksum of 2026-12-29", file=sys.stderr)
        return 1
    with open(table, encoding="latin1", newline="") as f:
        held = [r for r in csv.DictReader(f) if r["strain.code"] in STRAINS]
    held.sort(key=lambda r: (int(r["strain.code"]), float(r["T.C"])))
    with open(FILE, "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["strain_code", "name", "celsius", "rate_per_hour", "first_source"])
        for r in held:
            writer.writerow([r["strain.code"], " ".join(r["binomial.name"].split()), f"{float(r['T.C']):.1f}",
                             f"{60 * float(r['rate.per.minute']):.4f}", STRAINS[r["strain.code"]]])
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.write(f"{digest(FILE)}  extract/rates.csv\n")
    return 0


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        if f.read().split()[0] != digest(FILE):
            print("fetch.py: extract/rates.csv does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    with open(FILE, encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for name in dict.fromkeys(r["name"] for r in rows):
        p = [(float(r["celsius"]), float(r["rate_per_hour"])) for r in rows if r["name"] == name]
        best = max(p, key=lambda q: q[1])
        print(f"{name}: {len(p)} rates from {p[0][0]} to {p[-1][0]} C, best {best[1]:.3f}/h at {best[0]} C, doubling time"
              f" {60 * math.log(2) / best[1]:.1f} min")
        print("   ", "  ".join(f"{t:g}:{100 * r / best[1]:.0f}%" for t, r in p))
    return 0


def main():
    if sys.argv[1:] == ["--summary"]:
        return summary()
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    return download(sys.argv[1])


if __name__ == "__main__":
    sys.exit(main())
