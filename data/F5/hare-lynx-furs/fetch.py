"""Get the fur records of the snowshoe hare and the Canada lynx, 1845 to 1935, and write the extract.

The source is a text file of a course page of Whitman College. Each row has a year, the hares and the lynx, in thousands
of pelts. The numbers were read from a printed graph, so they carry an error of reading. README.md tells the history.

The file is data from outside. The script reads it only as text.

Run: python3 -I fetch.py --download  downloads the file into raw/, checks its sum, then writes extract/ and SHA256SUMS
     python3 -I fetch.py             downloads nothing, writes extract/ and SHA256SUMS from raw/
     python3 -I fetch.py --check     writes nothing, checks the files against SHA256SUMS
The script needs only the Python standard library.
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "http://people.whitman.edu/~hundledr/courses/M250F03/LynxHare.txt"
SHA256 = "47d957b8eb72d772d87a514e9afc8be03586eb314c49a8ae0a4adcbe58b2164f"
RAW = "raw/LynxHare.txt"
OUT = "extract/furs.csv"


def place(name):
    return os.path.join(HERE, *name.split("/"))


def digest(name):
    with open(place(name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def extract():
    if digest(RAW) != SHA256:
        sys.exit("The raw file is not the file of 2026-12-29.")
    rows = []
    with open(place(RAW), encoding="utf8") as f:
        for line in f:
            part = line.split()
            if len(part) == 3:
                rows.append((int(float(part[0])), float(part[1]), float(part[2])))
    if [r[0] for r in rows] != list(range(1845, 1936)):
        sys.exit("A year is missing.")
    with open(place(OUT), "w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["year", "hare_thousand_pelts", "lynx_thousand_pelts"])
        out.writerows((y, f"{h:.2f}", f"{x:.2f}") for y, h, x in rows)
    with open(place("SHA256SUMS"), "w", encoding="utf8") as f:
        f.writelines(f"{digest(name)}  {name}\n" for name in (RAW, OUT))
    print(len(rows), "years in", OUT)


def check():
    with open(place("SHA256SUMS"), encoding="utf8") as f:
        for line in f:
            want, name = line.split()
            if digest(name) != want:
                sys.exit(f"{name} is not the file of SHA256SUMS")
    print("The files are those of SHA256SUMS.")


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        check()
    else:
        if "--download" in sys.argv[1:]:
            with urllib.request.urlopen(URL, timeout=60) as answer, open(place(RAW), "wb") as f:
                f.write(answer.read())
        extract()
