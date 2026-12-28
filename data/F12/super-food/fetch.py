"""Make the extracts of the data lab "The super-food" of F12, Chapter 16: two tables that have nothing to do with each other.

Table 1: the avocado harvest of the world and of each country in tonnes, from FAOSTAT of the Food and Agriculture
Organization of the United Nations, as Our World in Data gives it (ref fao2025avocado).
Table 2: the number of children of 1,000 born alive who die before the age of five, an estimate of the UN Inter-agency Group
for Child Mortality Estimation, as the World Bank gives it (ref worldbank2024under5).

extract/super-food.csv: the world, each year from 2000 to 2024, with one column that this script calculates:
of 1,000 children, those who reach the age of five = 1,000 - those who die before.
extract/no-harvest.csv: eight countries with no row in table 1, in 2000 and in 2024.

Run: uv run --no-project python -I fetch.py FOLDER
     downloads the two tables into FOLDER, an empty folder outside this repository, unless they are there; then writes the
     extracts and SHA256SUMS here. The files are data from outside: never run a file from them.
"""

import csv
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILES = {
    "avocado-production.csv": "https://ourworldindata.org/grapher/avocado-production.csv?v=1&csvType=full&useColumnShortNames=true",
    "wb.json": "https://api.worldbank.org/v2/country/all/indicator/SH.DYN.MORT?format=json&per_page=20000&date=2000:2024",
}
YEARS = range(2000, 2025)
NO_HARVEST = ["BGD", "IND", "JPN", "KAZ", "KHM", "MNG", "THA", "GBR"]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    for name, url in FILES.items():
        if not (folder / name).exists():
            with urllib.request.urlopen(url, timeout=120) as answer:
                (folder / name).write_bytes(answer.read())
    harvest = {}
    with (folder / "avocado-production.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.reader(f):
            if row[2].isdigit() and row[3]:
                harvest.setdefault(row[1], {})[int(row[2])] = float(row[3])
    deaths = {}
    for row in json.loads((folder / "wb.json").read_text(encoding="utf-8-sig"))[1]:
        if row["value"] is not None:
            deaths.setdefault(row["countryiso3code"], {"name": row["country"]["value"]})[int(row["date"])] = row["value"]
    out = HERE / "extract"
    out.mkdir(exist_ok=True)
    with (out / "super-food.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "avocado_harvest_million_tonnes", "die_before_five_of_1000", "reach_five_of_1000"])
        for y in YEARS:
            d = deaths["WLD"][y]
            w.writerow([y, f"{harvest['OWID_WRL'][y] / 1e6:.2f}", f"{d:.1f}", f"{1000 - d:.1f}"])
    with (out / "no-harvest.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "reach_five_of_1000_in_2000", "reach_five_of_1000_in_2024"])
        for code in NO_HARVEST:
            assert code not in harvest, f"{code} has a harvest in table 1"
            d = deaths[code]
            w.writerow([d["name"], f"{1000 - d[2000]:.1f}", f"{1000 - d[2024]:.1f}"])
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for path, name in [(folder / n, n) for n in FILES] + [(out / n, f"extract/{n}") for n in ("super-food.csv", "no-harvest.csv")]:
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    print("25 years of the world and 8 countries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
