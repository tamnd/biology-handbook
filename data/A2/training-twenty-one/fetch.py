"""Make the three extracts of this folder: how 21 people answered to two kinds of training, as counts.

Source: the table S1 of Bonafiglia and others 2016, PLOS ONE 11: e0167790 (ref bonafiglia2016), under CC BY 4.0. The
script loads the workbook of the journal, takes the highest oxygen uptake before and after each programme, and counts
people in steps. The workbook has one row for each person. The extracts have no such row: they hold only counts.

Run: python -I fetch.py
     asks journals.plos.org for one file of 18 kB, and writes extract/*.csv and SHA256SUMS here. It needs no other package.
"""

import csv
import hashlib
import io
import math
import re
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
URL = "https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0167790.s001"
X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
ERROR = 107          # mL of oxygen a minute: two times the typical error of the test, as the paper gives it


def cells(book):
    """The rows of the first sheet, each as a map from the letter of the column to its value."""
    with zipfile.ZipFile(io.BytesIO(book)) as z:
        words = ["".join(t.text or "" for t in s.iter(X + "t")) for s in ElementTree.fromstring(z.read("xl/sharedStrings.xml"))]
        sheet = ElementTree.fromstring(z.read("xl/worksheets/sheet1.xml"))
    for row in sheet.iter(X + "row"):
        out = {}
        for c in row.iter(X + "c"):
            v = c.find(X + "v")
            if v is not None and v.text is not None:
                out[re.match("[A-Z]+", c.get("r")).group()] = words[int(v.text)] if c.get("t") == "s" else float(v.text)
        yield out


def answer(change):
    return "more" if change > ERROR else "less" if change < -ERROR else "within the error"


def write(name, head, rows):
    with (HERE / "extract" / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "data-fetch/1.0"}), timeout=120) as r:
    BOOK = r.read()

period, change, start = 0, {}, {}
for row in cells(BOOK):
    first = row.get("A")
    if isinstance(first, str) and "Period" in first:
        period = int(first.strip()[-1])
    elif isinstance(first, float) and row.get("B") in ("END", "SIT"):
        change.setdefault(first, {})[row["B"]] = row["G"] - row["F"]
        if period == 1:
            start[first] = row["C"]
assert len(change) == len(start) == 21 and all(len(v) == 2 for v in change.values())

NAMES = {"END": "steady cycling", "SIT": "short sprints"}
rows = []
for key, name in NAMES.items():
    bins = Counter(math.floor(v[key] / 100) * 100 for v in change.values())
    rows += [[name, low, low + 100, bins[low]] for low in range(min(bins), max(bins) + 1, 100)]
write("change-in-steps.csv", ["programme", "from_ml_per_min", "below_ml_per_min", "people"], rows)

pairs = Counter((answer(v["END"]), answer(v["SIT"])) for v in change.values())
words = ("more", "within the error", "less")
write("both-programmes.csv", ["after_steady_cycling", "after_short_sprints", "people"], [[a, b, pairs[a, b]] for a in words for b in words])

bins = Counter(math.floor(v / 4) * 4 for v in start.values())
write("start-in-steps.csv", ["from_ml_per_kg_min", "below_ml_per_kg_min", "people"], [[low, low + 4, bins[low]] for low in range(min(bins), max(bins) + 1, 4)])

with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
    for p in sorted((HERE / "extract").glob("*.csv")):
        f.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  extract/{p.name}\n")
for key, name in NAMES.items():
    vals = sorted(v[key] for v in change.values())
    print(f"{name}: mean {sum(vals) / 21:.0f}, middle person {vals[10]:.0f}, from {vals[0]:.0f} to {vals[-1]:.0f} mL a minute")
print(dict(pairs))
