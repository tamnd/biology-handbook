"""Write the extract of B1, Chapter 8: living Escherichia coli in heated strawberry nectar, counted at four times and three temperatures.

The rows are typed from the sheet "Microbial count" of the file lab_microbial_count.xlsx in the open data set of Pavón-Vargas and
Alfonsi (2024), https://zenodo.org/records/13938958, licence CC BY 4.0, read on 2026-12-29. The strain is ATCC 8739, a harmless
stand-in. Two samples were counted for each time and temperature. `colonies` is the number of colonies on the plate, and
`step` the dilution of the plate as a power of ten; living cells in a millilitre = colonies / 10^step.

`t_min` 0 is the same pair of counts for all three temperatures, as in the file. A count of 0 colonies at the step -1 means:
none found, fewer than about 10 in a millilitre. It does not mean that no cell was alive.

Run: python fetch.py           writes extract/heat-ecoli.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "heat-ecoli.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["temperature_c", "t_min", "sample", "colonies", "step", "log10_per_ml"]

START = [(265, -5), (340, -5)]
COUNTS = {
    60: {0.5: [(145, -5), (121, -5)], 1: [(19, -5), (52, -5)], 2: [(187, -3), (21, -4)]},
    65: {0.5: [(8, -5), (12, -5)], 1: [(91, -3), (117, -3)], 2: [(3, -3), (22, -2)]},
    70: {0.5: [(12, -2), (27, -2)], 1: [(1, -1), (1, -1)], 2: [(0, -1), (0, -1)]},
}


def build_rows():
    rows = []
    for temp, times in COUNTS.items():
        for t, pair in {0: START, **times}.items():
            for k, (n, step) in enumerate(pair, 1):
                rows.append([temp, t, k, n, step, f"{math.log10(n) - step:.2f}" if n else ""])
    return rows


def text():
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(HEAD)
    out.writerows(build_rows())
    return buf.getvalue().encode("utf-8")


def main():
    data = text()
    line = f"{hashlib.sha256(data).hexdigest()}  extract/heat-ecoli.csv\n"
    if "--check" in sys.argv:
        with open(OUT, "rb") as f, open(SUMS, encoding="utf-8") as s:
            ok = f.read() == data and s.read() == line
        print("ok" if ok else "the extract differs from the rows")
        return 0 if ok else 1
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(build_rows())} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
