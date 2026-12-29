"""Write the extract for F5, Chapter 12: the females of the black robin on the island of Rangatira.

The rows were typed from the text of Hautphenne and Patch, 2024 (refs/hautphenne2024.yaml), read as arXiv 2110.05067
on 2026-12-28. Each row is one year with the number of females that were counted. There are no counts from 1999 to
2009, because the work had no money in those years. From 1989 on the birds of Rangatira lived without management.

Run: python fetch.py           writes extract/black-robin-counts.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "black-robin-counts.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["year", "females", "source", "doi", "note"]

SOURCE = "hautphenne2024"
DOI = "10.18637/jss.v111.i05"

ROWS = [
    [1989, 30, SOURCE, DOI, ""],
    [1990, 37, SOURCE, DOI, ""],
    [1991, 35, SOURCE, DOI, ""],
    [1992, 35, SOURCE, DOI, ""],
    [1993, 42, SOURCE, DOI, ""],
    [1994, 39, SOURCE, DOI, ""],
    [1995, 50, SOURCE, DOI, ""],
    [1996, 50, SOURCE, DOI, ""],
    [1997, 57, SOURCE, DOI, ""],
    [1998, 61, SOURCE, DOI, ""],
    [2010, 86, SOURCE, DOI, ""],
    [2011, 98, SOURCE, DOI, ""],
    [2012, 94, SOURCE, DOI, ""],
    [2013, 108, SOURCE, DOI, ""],
    [2014, 117, SOURCE, DOI, ""],
    [2015, 118, SOURCE, DOI, ""],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/black-robin-counts.csv\n"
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
    print(f"{len(ROWS)} rows in extract/black-robin-counts.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
