"""Check the table of the shrimp larvae, and get the paper that it was copied from.

The 18 rows of extract/survivors.csv were added up by hand from the printed Appendix Table 1 of Sandifer (1973), Fishery
Bulletin 71(1), 115 to 123. No program can read that table with safety, because the scan has faults. The script gets the
paper, compares its checksum with the copy that was read, and prints the table, so that a person can compare the two.

Run: python3 -I fetch.py FOLDER     downloads the paper into FOLDER and compares its checksum
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the table
The script needs only the Python standard library.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://spo.nmfs.noaa.gov/sites/default/files/pdf-content/1973/711/sandifer.pdf"
PAPER = "33eda2c79483392b6c8bc91f1bc21882a638d7f90d35c1dff93577b1b8938373"
TABLE = os.path.join(HERE, "extract", "survivors.csv")


def digest(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "sandifer.pdf")
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=90) as answer, open(path, "wb") as f:
            f.write(answer.read())
    same = digest(path) == PAPER
    print("the paper is the copy that was read" if same else "the file differs from the copy that was read")
    return 0 if same else 1


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        if f.read().split()[0] != digest(TABLE):
            print("fetch.py: extract/survivors.csv does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    with open(TABLE, encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for warm in ("20", "25", "30"):
        mine = [r for r in rows if r["temperature_c"] == warm]
        print(warm, "C:", ", ".join(f"{r['salinity_per_mille']} per mille {r['postlarvae']} of {r['larvae']}"
                                    f" ({100 * int(r['postlarvae']) / int(r['larvae']):.0f} %)" for r in mine))
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--summary"]:
        sys.exit(summary())
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        sys.exit(2)
    sys.exit(download(sys.argv[1]))
