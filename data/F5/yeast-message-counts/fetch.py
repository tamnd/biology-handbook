"""Write the extract for F5, Chapter 12: messenger RNA counted in single cells of baker's yeast.

The rows were typed from Gandhi and co-workers, 2011 (refs/gandhi2011.yaml), opened on 2026-12-28 at Europe PMC
(PMC3058351). Each row is one gene in one experiment: the mean number of messages in a cell, the standard deviation
between cells, and the number of cells. The genes MDN1, PRP8 and KAP104 are steady: the cell uses them all the time.
The GAL genes were switched on with the sugar galactose. Two genes were counted in the same cells each time.

Run: python fetch.py           writes extract/yeast-message-counts.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "yeast-message-counts.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["group", "gene", "mean", "sd", "cells", "source", "doi", "note"]

SOURCE = "gandhi2011"
DOI = "10.1038/nsmb.1934"

ROWS = [
    ["steady", "MDN1", 4.3, 2.4, 369, SOURCE, DOI, ""],
    ["steady", "PRP8", 2.5, 1.4, 369, SOURCE, DOI, ""],
    ["steady", "PRP8", 3.1, 1.8, 179, SOURCE, DOI, ""],
    ["steady", "KAP104", 3.3, 1.5, 179, SOURCE, DOI, ""],
    ["steady", "MDN1", 4.4, 2.4, 260, SOURCE, DOI, ""],
    ["steady", "KAP104", 3.1, 1.6, 260, SOURCE, DOI, ""],
    ["switched on", "GAL7", 10.6, 9.9, 195, SOURCE, DOI, ""],
    ["switched on", "GAL1", 9.0, 11.1, 195, SOURCE, DOI, ""],
    ["switched on", "GAL10", 7.6, 8.1, 325, SOURCE, DOI, ""],
    ["switched on", "GAL1", 9.2, 10.4, 325, SOURCE, DOI, ""],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/yeast-message-counts.csv\n"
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
    print(f"{len(ROWS)} rows in extract/yeast-message-counts.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
