"""Write the extract for F5, Chapter 12: which bird populations of the California Channel Islands disappeared.

The values were READ FROM A GRAPH, Fig. 4 of Diamond and Jones, 1980 (refs/diamond1980.yaml), in a copy opened on
2026-12-28. The reading is good to about one point of a hundred. Each row is one class of population size, in breeding
pairs, with the percentage of the populations of this class that disappeared since the first surveys.

Run: python fetch.py           writes extract/channel-island-birds.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "channel-island-birds.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["pairs_low", "pairs_high", "percent_lost", "source", "doi", "note"]

SOURCE = "diamond1980"
DOI = ""

ROWS = [
    [1, 3, 45, SOURCE, DOI, "read from a graph"],
    [4, 10, 30, SOURCE, DOI, "read from a graph"],
    [11, 30, 8, SOURCE, DOI, "read from a graph"],
    [31, 100, 13, SOURCE, DOI, "read from a graph"],
    [101, 300, 0, SOURCE, DOI, "read from a graph"],
    [301, 1000, 5, SOURCE, DOI, "read from a graph"],
    [1001, 3000, 0, SOURCE, DOI, "read from a graph"],
    [3001, 10000, 0, SOURCE, DOI, "read from a graph"],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/channel-island-birds.csv\n"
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
    print(f"{len(ROWS)} rows in extract/channel-island-birds.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
