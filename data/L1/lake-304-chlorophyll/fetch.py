"""Write the extract of the chlorophyll of Lake 304 of L1, Chapter 16, and check it.

The rows were read by eye from the graph of Fig. 2 of schindler1974 (Science 184:897), on an enlarged image of the page.
The paper prints no table. A second reading of the summer points gave the same values to about 1 microgram in a litre,
and the days are right to about three days. `chlorophyll` is chlorophyll a in micrograms for each litre of the upper
water of the lake.

Run: python fetch.py           writes extract/chlorophyll.csv, then SHA256SUMS
     python fetch.py --check   checks the file against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

ROWS = [  # year, month, day, chlorophyll
    (1968, 6, 14, 3), (1968, 7, 5, 6), (1968, 11, 8, 6), (1969, 4, 22, 1), (1969, 5, 6, 4), (1969, 6, 3, 5),
    (1969, 6, 19, 5), (1969, 7, 2, 4), (1969, 7, 14, 4), (1969, 7, 28, 5), (1969, 8, 26, 5), (1969, 9, 9, 8),
    (1969, 9, 24, 11), (1969, 10, 9, 10), (1969, 10, 21, 9), (1969, 11, 13, 8), (1969, 12, 10, 14),
    (1970, 1, 21, 12), (1970, 2, 20, 26), (1970, 4, 7, 6), (1970, 5, 6, 3), (1970, 5, 10, 8), (1970, 5, 14, 3),
    (1970, 5, 20, 1), (1970, 6, 9, 2), (1970, 7, 1, 4), (1970, 7, 27, 3), (1970, 9, 18, 12), (1970, 10, 1, 13),
    (1970, 10, 13, 20), (1970, 10, 29, 22), (1970, 12, 6, 33), (1971, 1, 21, 11), (1971, 3, 30, 2),
    (1971, 5, 4, 2), (1971, 5, 17, 5), (1971, 5, 26, 5), (1971, 6, 2, 8), (1971, 6, 8, 12), (1971, 6, 17, 7),
    (1971, 6, 24, 13), (1971, 6, 29, 17), (1971, 7, 5, 22), (1971, 7, 13, 32), (1971, 7, 20, 25),
    (1971, 7, 26, 34), (1971, 8, 3, 36), (1971, 8, 16, 48), (1971, 8, 25, 36), (1971, 9, 2, 32), (1971, 9, 9, 27),
    (1971, 9, 15, 30), (1971, 9, 22, 33), (1971, 9, 28, 31), (1971, 10, 5, 23), (1971, 10, 13, 20),
    (1971, 10, 19, 22), (1971, 10, 27, 29), (1971, 11, 8, 25), (1971, 12, 14, 6), (1972, 1, 17, 3),
    (1972, 2, 14, 3), (1972, 4, 5, 6), (1972, 5, 6, 4), (1972, 5, 17, 3), (1972, 5, 30, 3), (1972, 6, 13, 12),
    (1972, 6, 28, 7), (1972, 7, 12, 12), (1972, 7, 26, 12), (1972, 8, 8, 20), (1972, 8, 22, 31), (1972, 9, 5, 115),
    (1972, 9, 20, 39), (1972, 10, 3, 22), (1972, 10, 17, 15), (1972, 11, 13, 28), (1972, 12, 12, 8),
    (1973, 1, 23, 3), (1973, 2, 14, 4), (1973, 3, 19, 6), (1973, 4, 10, 22), (1973, 4, 29, 9), (1973, 5, 15, 7),
    (1973, 5, 30, 12), (1973, 6, 12, 16), (1973, 6, 27, 16), (1973, 7, 11, 5), (1973, 7, 24, 6), (1973, 8, 7, 7),
    (1973, 8, 20, 9), (1973, 9, 7, 11), (1973, 9, 19, 9), (1973, 10, 3, 6),
]

FILES = {"extract/chlorophyll.csv": (["year", "month", "day", "chlorophyll"], ROWS)}


def text(head, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(head)
    out.writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    data = {name: text(*spec) for name, spec in FILES.items()}
    sums = "".join(f"{hashlib.sha256(b).hexdigest()}  {name}\n" for name, b in data.items())
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for name, b in data.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == b
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, b in data.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(b)
        print(name)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
