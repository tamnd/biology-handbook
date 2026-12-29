"""Write the extract of the carbon dioxide of the air at Mauna Loa of L1, Chapter 16, and check it.

The source is the file of monthly means of the NOAA Global Monitoring Laboratory, co2_mm_mlo.csv, opened in December
2026 (the file says: created on Wed Dec 16 2026). The script keeps four of its eight columns and stops at LAST, so
that a later file adds no rows. NOAA corrects the newest months of the file for about a year, so a new download can
differ from the extract in the last rows.

Run: python fetch.py               downloads the file, writes extract/monthly.csv and extract/annual.csv, then SHA256SUMS
     python fetch.py --file PATH   the same from a file that you have downloaded
     python fetch.py --check       checks the extract against SHA256SUMS and its own sums, and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
URL = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv"
LAST = (2026, 11)
NAMES = ("extract/monthly.csv", "extract/annual.csv")


def table(head, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(head)
    out.writerows(rows)
    return buf.getvalue().encode("utf-8")


def annual(rows):
    """The mean of the twelve months of each full year, to 0.01 parts in a million."""
    years = {}
    for year, _, ppm, _ in rows:
        years.setdefault(int(year), []).append(float(ppm))
    return [(y, f"{sum(v) / 12:.2f}") for y, v in sorted(years.items()) if len(v) == 12]


def extract(raw):
    rows = []
    for line in raw.splitlines():
        if not line[:1].isdigit():
            continue
        year, month, _, ppm, trend = line.split(",")[:5]
        if (int(year), int(month)) <= LAST:
            rows.append((year, month, ppm, trend))
    return {NAMES[0]: table(["year", "month", "ppm", "ppm_without_season"], rows),
            NAMES[1]: table(["year", "ppm"], annual(rows))}


def check():
    with open(SUMS, encoding="utf-8") as f:
        want = dict(reversed(line.split()) for line in f if line.strip())
    data = {}
    for name in NAMES:
        with open(os.path.join(HERE, name), "rb") as f:
            data[name] = f.read()
    same = all(hashlib.sha256(b).hexdigest() == want.get(name) for name, b in data.items())
    months = list(csv.reader(io.StringIO(data[NAMES[0]].decode("utf-8"))))[1:]
    same = same and table(["year", "ppm"], annual(months)) == data[NAMES[1]]
    print("The extract is right." if same else "The extract differs from SHA256SUMS or from its own sums.")
    return 0 if same else 1


def main():
    args = sys.argv[1:]
    if "--check" in args:
        return check()
    if "--file" in args:
        with open(args[args.index("--file") + 1], encoding="utf-8") as f:
            raw = f.read()
    else:
        with urllib.request.urlopen(URL, timeout=60) as r:
            raw = r.read().decode("utf-8")
    data = extract(raw)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, b in data.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(b)
        print(name)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write("".join(f"{hashlib.sha256(b).hexdigest()}  {name}\n" for name, b in data.items()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
