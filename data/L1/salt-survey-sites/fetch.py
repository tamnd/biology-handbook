"""Write the extract of the survey of salt and ants of L1, Chapter 1: the 17 ant communities, and check it.

The rows were typed from Table 1 of kaspari2008 (a key of refs/), which was read in PubMed Central on 2026-12-29. The
values are facts, and nothing was downloaded. The paper shows the use of salt by each community only in a plot, so this
extract holds no use of salt. It holds the place of each community, its distance from the sea in kilometres, the number
of transects (one place had single trees in their stead, and its number is empty), the base of the food web (`green` for
living plants, `brown` for dead litter) and the temperature of the ground in degrees Celsius (empty where the table has
none).

Run: python fetch.py           writes extract/salt-survey-sites.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "salt-survey-sites.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["site", "region", "distance_km", "transects", "web", "temperature_c"]

ROWS = [
    ["Cicra", "Peru", 2757, 6, "brown", 26.7],
    ["Iquitos", "Peru", 2028, 5, "brown", 25.5],
    ["ACTS litter", "Peru", 1920, 5, "brown", 26.7],
    ["ACTS canopy", "Peru", 1920, "", "green", ""],
    ["Ranch", "Oklahoma", 676, 4, "green", 25.6],
    ["Lake", "Oklahoma", 676, 4, "brown", 27.3],
    ["Oak", "Arkansas", 567, 5, "brown", 27.5],
    ["Cut", "Arkansas", 452, 5, "brown", 27.0],
    ["Hayfield", "Arkansas", 448, 5, "green", 30.3],
    ["Stateline", "Arizona", 389, 4, "green", 28.5],
    ["SWRS", "Arizona", 389, 4, "brown", 29.2],
    ["La Selva", "Costa Rica", 76, 5, "brown", 27.5],
    ["Everglades", "Florida", 48, 5, "green", 28.2],
    ["BCI", "Panama", 30, 5, "brown", 25.7],
    ["BCI clearing", "Panama", 30, 1, "green", 32.5],
    ["Scrub", "Florida", 4, 4, "green", 34.1],
    ["Hammock", "Florida", 4, 4, "brown", 32.0],
]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/salt-survey-sites.csv\n"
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
    print(f"{len(ROWS)} rows in extract/salt-survey-sites.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
