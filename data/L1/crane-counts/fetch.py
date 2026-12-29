"""Write the extract of the whooping crane counts of L1, Chapter 6, and check it.

The rows were typed from three printed tables, opened in December 2026 (see CITATION.md). A count in a table is a fact,
and no table has all the years, so there is nothing to download.

`counts.csv`   the winter flock of the Aransas-Wood Buffalo population, 1938-39 to 2005-06: adults, young, total. The
               year is the year in which the winter begins. The rows are the "original count data" of prrip2007.
`louisiana.csv` the flock of Louisiana, which did not migrate, 1938-39 to 1950-51: total only, from the recovery plan.
`surveys.csv`  the estimates from aerial surveys, 2015-16 to 2024-25, with the 95 percent interval. These are estimates
               for the primary survey area, and the method differs from the counts before.

Run: python fetch.py           writes the three files, then SHA256SUMS
     python fetch.py --check   checks the files against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

# winter that begins in the year, birds in adult plumage, young birds of the last summer, total
COUNTS = [
    (1938, 14, 4, 18), (1939, 15, 7, 22), (1940, 21, 5, 26), (1941, 13, 2, 15),
    (1942, 15, 4, 19), (1943, 16, 5, 21), (1944, 15, 3, 18), (1945, 14, 3, 17),
    (1946, 22, 3, 25), (1947, 25, 6, 31), (1948, 27, 3, 30), (1949, 30, 4, 34),
    (1950, 26, 5, 31), (1951, 20, 5, 25), (1952, 19, 2, 21), (1953, 21, 3, 24),
    (1954, 21, 0, 21), (1955, 20, 8, 28), (1956, 22, 2, 24), (1957, 22, 4, 26),
    (1958, 23, 9, 32), (1959, 31, 2, 33), (1960, 30, 6, 36), (1961, 34, 5, 39),
    (1962, 32, 0, 32), (1963, 28, 7, 35), (1964, 32, 10, 42), (1965, 36, 8, 44),
    (1966, 38, 5, 43), (1967, 39, 9, 48), (1968, 44, 6, 50), (1969, 48, 8, 56),
    (1970, 51, 6, 57), (1971, 54, 5, 59), (1972, 46, 5, 51), (1973, 47, 2, 49),
    (1974, 47, 2, 49), (1975, 49, 8, 57), (1976, 57, 12, 69), (1977, 62, 10, 72),
    (1978, 68, 7, 75), (1979, 70, 6, 76), (1980, 72, 6, 78), (1981, 71, 2, 73),
    (1982, 67, 6, 73), (1983, 68, 7, 75), (1984, 71, 15, 86), (1985, 81, 16, 97),
    (1986, 89, 21, 110), (1987, 109, 25, 134), (1988, 116, 18, 134), (1989, 126, 20, 146),
    (1990, 133, 13, 146), (1991, 124, 8, 132), (1992, 121, 15, 136), (1993, 127, 16, 143),
    (1994, 125, 8, 133), (1995, 130, 28, 158), (1996, 144, 16, 160), (1997, 152, 30, 182),
    (1998, 165, 18, 183), (1999, 171, 17, 188), (2000, 171, 9, 180), (2001, 161, 15, 176),
    (2002, 169, 16, 185), (2003, 169, 25, 194), (2004, 183, 34, 217), (2005, 190, 30, 220),
]
LOUISIANA = [(1938 + k, n) for k, n in enumerate([11, 13, 6, 6, 5, 4, 3, 2, 2, 1, 1, 1, 0])]
# winter that begins in the year, estimate, low and high end of the 95 percent interval
SURVEYS = [(2015, 463, 392, 549), (2016, 489, 428, 555), (2017, 505, 439, 576), (2018, 504, 412, 660),
           (2019, 506, 342, 678), (2021, 543, 426, 781), (2022, 536, 443, 644), (2024, 557, 478, 645)]

FILES = {"extract/counts.csv": (["winter", "adults", "young", "total"], COUNTS),
         "extract/louisiana.csv": (["winter", "total"], LOUISIANA),
         "extract/surveys.csv": (["winter", "estimate", "low", "high"], SURVEYS)}

for _year, _adults, _young, _total in COUNTS:
    if _adults + _young != _total:
        raise SystemExit(f"adults and young do not add up in {_year}")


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
