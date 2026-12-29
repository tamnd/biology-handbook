"""Write the extract for the figure and the data lab of E4, Chapter 14: iridium in Hole 577B on Shatsky Rise.

The values were copied by hand from Table 1 on page 534 of Michel, Asaro, W. Alvarez and L. W. Alvarez, 1985, in the
Initial Reports of the Deep Sea Drilling Project, volume 86, chapter 21 (refs/michel1985.yaml). The table was read twice
against the image of the page. The report is a publication of the United States government.

Depths are centimetres below the top of a section of Core 1. Section 1 is the top of the core and Section 6 its foot,
so depth grows downwards and time runs upwards. The rows stand for all 77 samples of the table.

Each row of the kind `sample` is one slice of 1 cm. A row of the kind `pooled` is one value that the paper prints for
several samples together, so far from the peak that each one was near the limit of the method. The column `samples`
counts them, and `top_cm` and `bottom_cm` are then the ends of the stretch from which they came, not of one slice.
The last such value joins the lowest sample of Section 5 with the four of Section 6, so its row has no ends.
`error_ppb` is one standard deviation as printed. The authors put the boundary, from its microscopic fossils of
plankton, at 72 cm of Section 4; `side` says on which side a sample lies. They mark the slice 72 to 73 cm with a star.

Run: python fetch.py           writes extract/iridium-577b.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The table was read on 2026-12-29.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "iridium-577b.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["section", "top_cm", "bottom_cm", "kind", "samples", "ir_ppb", "error_ppb", "side", "source", "doi"]
DOI = "10.2973/dsdp.proc.86.121.1985"
BOUNDARY = 72

# Section 4, one slice of 1 cm: top of the slice, iridium in parts per billion, error (text, so that digits stay).
SINGLE = """
35 0.058 0.014
40 0.048 0.007
45 0.117 0.016
50 0.110 0.014
51 0.194 0.033
52 0.272 0.029
53 0.166 0.025
54 0.261 0.023
55 0.443 0.044
56 0.59 0.05
57 0.83 0.05
58 0.85 0.04
59 1.21 0.06
60 1.68 0.07
61 1.95 0.10
62 2.74 0.12
63 3.05 0.13
64 3.64 0.16
65 4.55 0.20
66 4.75 0.19
67 4.97 0.21
68 4.96 0.21
69 5.33 0.21
70 5.61 0.22
71 4.55 0.18
72 5.35 0.21
73 2.50 0.08
74 1.57 0.05
75 0.670 0.034
76 0.601 0.036
77 1.07 0.08
78 0.83 0.08
79 0.465 0.044
80 0.557 0.050
81 0.87 0.06
82 0.82 0.06
83 0.53 0.04
84 0.257 0.030
85 0.229 0.020
90 0.102 0.013
100 0.059 0.011
110 0.297 0.025
"""

# Section, top, bottom, number of samples, iridium, error, side.
POOLED = [
    ("1", 10, 141, 5, "0.039", "0.008", "above"),
    ("2", 10, 121, 4, "0.073", "0.009", "above"),
    ("3", 20, 141, 7, "0.016", "0.006", "above"),
    ("4", 1, 31, 4, "0.019", "0.006", "above"),
    ("4", 120, 151, 4, "0.019", "0.003", "below"),
    ("5", 20, 101, 5, "0.012", "0.004", "below"),
    ("5 and 6", "", "", 5, "0.010", "0.006", "below"),
]


def rows():
    singles = []
    for line in SINGLE.split("\n"):
        if line.strip():
            top, ir, err = line.split()
            side = "above" if int(top) < BOUNDARY else "below"
            singles.append(["4", int(top), int(top) + 1, "sample", 1, ir, err, side])
    singles.append(["5", 120, 121, "sample", 1, "0.14", "0.05", "below"])
    pooled = [[s, a, b, "pooled", n, ir, err, side] for s, a, b, n, ir, err, side in POOLED]
    for row in sorted(singles + pooled, key=lambda r: (r[0], r[1] if r[1] != "" else 999)):
        yield row + ["michel1985", DOI]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(rows())
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/iridium-577b.csv\n"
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
    print(f"{len(data.splitlines()) - 1} rows in extract/iridium-577b.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
