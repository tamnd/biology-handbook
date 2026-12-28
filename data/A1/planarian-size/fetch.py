"""Make extract/planarian-size.csv: length, area, dry mass and thickness of the flatworm Schmidtea mediterranea.

Source: two source data files of Thommen and others 2019, eLife 8:e38187 (ref thommen2019). Figure 3, figure supplement 2,
source data 1, sheets 1 and 2: area, length and dry mass of single worms. Figure 1, source data 1: wet and dry mass.

The thickness is not in the paper. This script calculates it: wet mass = 3.75 x dry mass (the middle of the ratio of 3.6 to 4.2
in the worms with a wet mass above 1 mg), volume = wet mass / 1.05 mg per cubic millimetre (a density that we assume),
thickness = volume / area. It is a mean over the whole body, so the middle of a worm is thicker than this number.

Run: uv run --no-project --with openpyxl python -I fetch.py FOLDER
     downloads the files into FOLDER, an empty folder outside this repository, unless they are there; then writes the
     extract and SHA256SUMS here. The files are data from outside: never run a file from them.
"""

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
BASE = "https://cdn.elifesciences.org/articles/38187/"
FILES = {"mass": "elife-38187-fig1-data1-v1.xlsx", "size": "elife-38187-fig3-figsupp2-data1-v1.xlsx"}
WET_PER_DRY, DENSITY = 3.75, 1.05


def number(v):
    return isinstance(v, (int, float))


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    for name in FILES.values():
        if not (folder / name).exists():
            with urllib.request.urlopen(BASE + name, timeout=120) as answer:
                (folder / name).write_bytes(answer.read())
    sheet = openpyxl.load_workbook(folder / FILES["mass"], data_only=True).active
    ratio = [r[0] / r[1] for r in sheet.iter_rows(min_row=2, values_only=True) if number(r[0]) and number(r[1]) and r[0] > 1]
    print(f"wet mass / dry mass, worms above 1 mg: {min(ratio):.2f} to {max(ratio):.2f}, n = {len(ratio)}")
    book = openpyxl.load_workbook(folder / FILES["size"], data_only=True)
    rows = [r[:3] for s in book.worksheets[:2] for r in s.iter_rows(min_row=2, values_only=True) if all(number(v) for v in r[:3])]
    rows.sort(key=lambda r: r[1])
    out = HERE / "extract" / "planarian-size.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["length_mm", "area_mm2", "dry_mass_mg", "thickness_mm"])
        for area, length, dry in rows:
            w.writerow([f"{length:.2f}", f"{area:.2f}", f"{dry:.3f}", f"{WET_PER_DRY * dry / DENSITY / area:.3f}"])
    print(f"{len(rows)} worms")
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for path, name in [(folder / n, n) for n in FILES.values()] + [(out, "extract/planarian-size.csv")]:
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
