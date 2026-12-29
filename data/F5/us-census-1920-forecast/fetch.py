"""Write the extract for F5, Chapter 4: the people of the United States, and the curve of 1920 that foretold them.

`people_thousand` for 1790 to 1910 was typed in from the table of Pearl and Reed, 1920 (refs/pearlreed1920.yaml). For
1920 to 2020 it holds the census numbers as Wikipedia lists them for each state and for the whole country
(refs/wikistates.yaml), rounded to thousands. The numbers of 1960 and later are the 50 states and the District of
Columbia minus Alaska and Hawaii, so that the area is the same as in 1920 to 1950. The column `part` says for which years
the curve was fitted (fit) and for which it was a forecast (later).

`curve_thousand` is the curve that the two authors printed, worked out by this script:
2930.3009 / (exp(-0.0313395 x) + 0.014854), with x in years from 1780.

Run: python fetch.py           writes extract/us-census.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The tables were read on 2026-12-29.
"""

import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "us-census.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

FIT = [3929, 5308, 7240, 9638, 12866, 17069, 23192, 31443, 38558, 50156, 62948, 75995, 91972]
SAME_AREA = {1920: 105710620, 1930: 122775046, 1940: 131669275, 1950: 150697361}
ALL, ALASKA, HAWAII = 0, 1, 2
FIFTY = {
    1960: (179323175, 226167, 632772),
    1970: (203211926, 300382, 768561),
    1980: (226545805, 401851, 964691),
    1990: (248709873, 550043, 1108229),
    2000: (281421906, 626932, 1211537),
    2010: (308745538, 710231, 1360301),
    2020: (331449281, 733391, 1455271),
}


def curve(year):
    return 2930.3009 / (math.exp(-0.0313395 * (year - 1780)) + 0.014854)


def rows():
    for i, n in enumerate(FIT):
        yield 1790 + 10 * i, n, "fit"
    for year, n in SAME_AREA.items():
        yield year, round(n / 1000), "later"
    for year, v in FIFTY.items():
        yield year, round((v[ALL] - v[ALASKA] - v[HAWAII]) / 1000), "later"


def text():
    return "year,people_thousand,curve_thousand,part\n" + "".join(
        f"{y},{n},{curve(y):.0f},{part}\n" for y, n, part in rows())


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/us-census.csv\n"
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
    print(line, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
