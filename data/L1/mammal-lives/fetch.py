"""Take the mammals with a complete record of their life out of AnAge, the database of animal ageing and longevity.

AnAge is one file with one line for each species. The script keeps each species of the class Mammalia that has all of
these: the age at which females mature, the number of young in a litter, the number of litters in a year, the adult mass,
the longest life on record, and a data quality that AnAge calls "acceptable" or "high".

The file is data from outside. The script reads it only as text, and it unpacks one named member of the archive.

Run: python3 -I fetch.py FOLDER     downloads into FOLDER (outside the repository), writes extract/mammals.csv and
                                    SHA256SUMS
     python3 -I fetch.py --summary  downloads nothing, checks SHA256SUMS and prints the main numbers of the extract
The script needs only the Python standard library. Build of AnAge: 15 (3 July 2023). Date of the download: 2026-12-28.
"""

import csv
import hashlib
import io
import math
import os
import statistics
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ADDRESS = "https://genomics.senescence.info/species/dataset.zip"
MEMBER = "anage_data.txt"
NAME = "mammals.csv"
KEEP = [("adult_mass_g", "Adult weight (g)"), ("female_maturity_d", "Female maturity (days)"),
        ("litter_size", "Litter/Clutch size"), ("litters_per_year", "Litters/Clutches per year"),
        ("longest_life_yr", "Maximum longevity (yrs)")]
HEAD = ["order", "species", "common_name"] + [new for new, _ in KEEP] + ["origin", "sample_size", "quality"]


def number(text):
    """The text when it is a number above 0, else None. The text stays as AnAge prints it."""
    try:
        return text if float(text) > 0 else None
    except ValueError:
        return None


def digest():
    with open(os.path.join(HERE, "extract", NAME), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def download(folder):
    if os.path.realpath(folder).startswith(os.path.realpath(os.path.join(HERE, "..", "..", "..")) + os.sep):
        print("fetch.py: the folder must be outside the repository", file=sys.stderr)
        return 2
    os.makedirs(folder, exist_ok=True)
    packed = os.path.join(folder, "dataset.zip")
    if not os.path.exists(packed):
        request = urllib.request.Request(ADDRESS, headers={"User-Agent": "data-fetch/1.0"})
        with urllib.request.urlopen(request, timeout=120) as answer:  # an error of the server stops the script
            body = answer.read()
        with open(packed, "wb") as f:
            f.write(body)
    with zipfile.ZipFile(packed) as z:
        text = z.read(MEMBER).decode("utf8")
    rows = []
    for r in csv.DictReader(io.StringIO(text), delimiter="\t"):
        values = [number(r[old]) for _, old in KEEP]
        if r["Class"] == "Mammalia" and r["Data quality"] in ("acceptable", "high") and None not in values:
            rows.append([r["Order"], f"{r['Genus']} {r['Species']}", r["Common name"]] + values
                        + [r["Specimen origin"], r["Sample size"], r["Data quality"]])
    rows.sort(key=lambda row: (row[0], row[1]))
    with open(os.path.join(HERE, "extract", NAME), "w", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(HEAD)
        writer.writerows(rows)
    with open(os.path.join(HERE, "SHA256SUMS"), "w", encoding="utf8") as f:
        f.write(f"{digest()}  extract/{NAME}\n")
    return 0


def line(x, y):
    """Slope, height at 0 and correlation of the best straight line through the points."""
    mx, my = statistics.mean(x), statistics.mean(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return slope, my - slope * mx, statistics.correlation(x, y)


def summary():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf8") as f:
        if f.read().split()[0] != digest():
            print(f"fetch.py: extract/{NAME} does not have the checksum of SHA256SUMS", file=sys.stderr)
            return 1
    with open(os.path.join(HERE, "extract", NAME), encoding="utf8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["mass"], r["age"], r["life"] = (float(r[k]) for k in ("adult_mass_g", "female_maturity_d", "longest_life_yr"))
        r["young"] = float(r["litter_size"]) * float(r["litters_per_year"])
    logs = {k: [math.log10(r[k]) for r in rows] for k in ("mass", "age", "young", "life")}
    print(len(rows), "species in", len({r["order"] for r in rows}), "orders")

    def show(name, group):
        print(f"  {name:26} {len(group):4} species, middle values: age at maturity"
              f" {statistics.median(r['age'] for r in group):6.0f} d,"
              f" {statistics.median(r['young'] for r in group):6.2f} young a year,"
              f" longest life {statistics.median(r['life'] for r in group):5.1f} yr")

    show("mature before 1 year", [r for r in rows if r["age"] < 365])
    show("mature from 1 year to under 3 years", [r for r in rows if 365 <= r["age"] < 1095])
    show("mature at 3 years or later", [r for r in rows if r["age"] >= 1095])
    small = [r for r in rows if 5 <= r["mass"] <= 50]
    print("adult mass from 5 to 50 g")
    for order in ("Chiroptera", "Rodentia", "Soricomorpha"):
        show(order, [r for r in small if r["order"] == order])
    print("lines through the logarithms")
    for x, y in (("age", "young"), ("age", "life"), ("mass", "age"), ("mass", "young"), ("mass", "life")):
        slope, height, r = line(logs[x], logs[y])
        print(f"  {y} on {x}: slope {slope:.3f}, height {height:.3f}, correlation {r:.2f}")

    def rest(y):
        slope, height, _ = line(logs["mass"], logs[y])
        return [b - slope * a - height for a, b in zip(logs["mass"], logs[y])]

    print(f"  young and age, both without the part of mass: correlation {statistics.correlation(rest('age'), rest('young')):.2f}")
    print(f"  life and age, both without the part of mass: correlation {statistics.correlation(rest('age'), rest('life')):.2f}")
    print("longest life against the line through mass, mean ratio")
    over = rest("life")
    for order in ("Chiroptera", "Primates", "Carnivora", "Artiodactyla", "Rodentia"):
        held = [v for v, r in zip(over, rows) if r["order"] == order]
        print(f"  {order:14} {len(held):4} species {10 ** statistics.mean(held):.2f}")
    return 0


def main():
    if sys.argv[1:] == ["--summary"]:
        return summary()
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print(__doc__, file=sys.stderr)
        return 2
    return download(sys.argv[1])


if __name__ == "__main__":
    sys.exit(main())
