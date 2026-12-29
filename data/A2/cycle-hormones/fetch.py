"""Make extract/cycle-hormones.csv: the middle 90 % of four hormones on each day of a menstrual cycle.

Source: two drawings of Mikael Häggström on Wikimedia Commons, "LH and FSH in menstrual cycle.svg" and "Estradiol and progesterone
in menstrual cycle.svg", which belong to the paper Häggström 2014 (ref haggstrom2014). Each bar of a drawing is the range from
the 5th to the 95th percentile on one day of the cycle, taken from the daily blood samples of 20 women in Stricker and others
2006 (ref stricker2006). This script reads the ends of the bars and turns them into concentrations with the grid lines of the
logarithmic scale. Read in this way, a value is right to about 5 %.

The day is counted from the day of ovulation, which is 0. The day before it is the day of the peak of LH.

Run: python3 -I fetch.py FOLDER
     downloads the drawings into FOLDER, an empty folder outside this repository, unless they are there; then writes the
     extract and SHA256SUMS here. The files are data from outside: never run a file from them.
"""

import csv
import hashlib
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = "https://commons.wikimedia.org/wiki/Special:FilePath/"
FILES = {"lh-fsh.svg": "LH_and_FSH_in_menstrual_cycle.svg", "oestradiol-progesterone.svg": "Estradiol_and_progesterone_in_menstrual_cycle.svg"}

# colour of the bars, top and bottom of the block in the drawing, unit, x of two grid lines and their values
HORMONES = {
    "LH": ("lh-fsh.svg", "#69ff7b", 0, 125, "IU/L", (150.85, 1.0), (530.22, 10.0)),
    "FSH": ("lh-fsh.svg", "#ff6969", 120, 260, "IU/L", (150.85, 1.0), (530.22, 10.0)),
    "oestradiol": ("oestradiol-progesterone.svg", "#00ffff", 200, 290, "pmol/L", (45.42, 100.0), (807.64, 10000.0)),
    "progesterone": ("oestradiol-progesterone.svg", "#d8b768", 180, 285, "nmol/L", (45.42, 0.1), (807.64, 10.0)),
}


def times(a, b):
    return (a[0] * b[0] + a[2] * b[1], a[1] * b[0] + a[3] * b[1], a[0] * b[2] + a[2] * b[3], a[1] * b[2] + a[3] * b[3],
            a[0] * b[4] + a[2] * b[5] + a[4], a[1] * b[4] + a[3] * b[5] + a[5])


def move(text):
    m = (1, 0, 0, 1, 0, 0)
    for name, args in re.findall(r"(\w+)\(([^)]*)\)", text or ""):
        a = [float(x) for x in re.split("[ ,]+", args.strip())]
        m = times(m, {"translate": lambda: (1, 0, 0, 1, a[0], a[1] if len(a) > 1 else 0), "scale": lambda: (a[0], 0, 0, a[-1], 0, 0), "matrix": lambda: tuple(a)}[name]())
    return m


def bars(element, m=(1, 0, 0, 1, 0, 0)):
    m = times(m, move(element.get("transform")))
    if element.tag.endswith("}rect"):
        x, y, wide, high = (float(element.get(k, 0)) for k in ("x", "y", "width", "height"))
        xs = sorted(m[0] * u + m[2] * v + m[4] for u, v in ((x, y), (x + wide, y + high)))
        ys = sorted(m[1] * u + m[3] * v + m[5] for u, v in ((x, y), (x + wide, y + high)))
        fill = re.search("fill:([^;]*)", element.get("style", ""))
        yield fill and fill[1].replace("#d9b868", "#d8b768"), ys[0], ys[1], xs[0], xs[1]
    for child in element:
        yield from bars(child, m)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = Path(sys.argv[1])
    for name, page in FILES.items():
        if not (folder / name).exists():
            with urllib.request.urlopen(urllib.request.Request(BASE + page, headers={"User-Agent": "Mozilla/5.0"}), timeout=120) as answer:
                (folder / name).write_bytes(answer.read())
    rows = []
    for hormone, (name, colour, top, bottom, unit, one, two) in HORMONES.items():
        found = sorted(b for b in bars(ET.parse(folder / name).getroot()) if b[0] == colour and top < b[1] < bottom)
        high = [b[2] - b[1] for b in found]
        ovulation = max(k for k, h in enumerate(high) if h > 15)
        power = (two[0] - one[0], two[1] / one[1])
        for k, b in enumerate(found):
            low, up = (one[1] * power[1] ** ((x - one[0]) / power[0]) for x in b[3:])
            rows.append([hormone, k - ovulation, f"{low:.3g}", f"{up:.3g}", unit])
        print(hormone, len(found), "days, from", -ovulation, "to", len(found) - 1 - ovulation)
    out = HERE / "extract" / "cycle-hormones.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        table = csv.writer(f, lineterminator="\n")
        table.writerow(["hormone", "day_from_ovulation", "low_5th", "high_95th", "unit"])
        table.writerows(rows)
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        for path, name in [(folder / n, n) for n in FILES] + [(out, "extract/cycle-hormones.csv")]:
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {name}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
