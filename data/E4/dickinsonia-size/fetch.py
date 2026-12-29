"""Make extract/dickinsonia-size.csv: the length and the width of 538 fossils of Dickinsonia costata from South Australia.

Source: supporting data set S1 of Evans, Droser and Gehling 2017, PLoS ONE 12(5): e0176874 (ref evans2017), the sheet
"TL vs. TW". The authors measured the fossils in the South Australian Museum and in the field at Nilpena, in millimetres.

Run: uv run --no-project --with openpyxl python -I fetch.py FOLDER
     downloads the file into FOLDER, an empty folder outside this repository, unless it is there; then writes the
     extract and SHA256SUMS here. The file is data from outside: never run a file from it.
"""

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
URL = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0176874.s005"
NAME = "s1.xlsx"


def number(v):
    return isinstance(v, (int, float))


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1]) / NAME
    if not path.exists():
        with urllib.request.urlopen(URL, timeout=120) as answer:
            path.write_bytes(answer.read())
    sheet = openpyxl.load_workbook(path, data_only=True)["TL vs. TW"]
    rows = [(r[3], r[4]) for r in sheet.iter_rows(min_row=2, values_only=True) if number(r[3]) and number(r[4])]
    rows.sort()
    out = HERE / "extract" / "dickinsonia-size.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["length_mm", "width_mm"])
        w.writerows([f"{a:.2f}", f"{b:.2f}"] for a, b in rows)
    print(f"{len(rows)} fossils")
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for p, name in ((path, NAME), (out, "extract/dickinsonia-size.csv")):
            f.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
