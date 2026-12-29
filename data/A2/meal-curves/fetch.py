"""Write the extract of the data lab "Read a breakfast in the blood" of A2, Chapter 8, and check it.

The numbers are the glucose under the skin of people without diabetes, before and after two breakfasts. They come from the
open files of Hall and others, "Glucotypes reveal new patterns of glucose dysregulation", PLoS Biology 16(7): e2005143,
2018 [@hall2018], under the licence CC BY 4.0. A small sensor under the skin gave one value every five minutes.

What the script does:
  1. It reads two files of the paper: S5 Data (the group of each person: diabetes, prediabetes or neither) and S6 Data
     (the glucose of the 30 people who ate the set meals).
  2. It keeps the 20 people with neither diabetes nor prediabetes, and the meals CF (cereal with milk and raisins) and
     PB (bread with peanut butter). Each person ate each meal on up to two mornings.
  3. Each recording starts 30 minutes before the meal, so minute 0 is the first time plus 30 minutes.
  4. It takes the value at each fifth minute from -30 to 120 on a straight line between the two nearest readings, turns
     mg/dL into mmol/L (divide by 18.016), and takes the mean of the two mornings of a person.
  5. For each minute it writes the number of people, the mean, and the quartiles. No row stands for one person.

Columns: meal, minute, people, mean_mmol_l, lower_quartile_mmol_l, median_mmol_l, upper_quartile_mmol_l

Run: python fetch.py S5FILE S6FILE   writes extract/meal-curves.csv and SHA256SUMS from the two downloaded files
     python fetch.py --check         checks the extract against SHA256SUMS, with no network
The two files are at https://doi.org/10.1371/journal.pbio.2005143.s014 and https://doi.org/10.1371/journal.pbio.2005143.s015.
"""

import collections
import csv
import datetime
import hashlib
import io
import os
import sqlite3
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "meal-curves.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = ["meal", "minute", "people", "mean_mmol_l", "lower_quartile_mmol_l", "median_mmol_l", "upper_quartile_mmol_l"]
MEALS = {"CF": "cereal", "PB": "bread"}
GRID = list(range(-30, 121, 5))
MG_PER_MMOL = 18.016


def at(points, x):
    """The value at minute x on the line between the two nearest readings."""
    for (a, u), (b, v) in zip(points, points[1:]):
        if a <= x <= b:
            return u + (v - u) * (x - a) / (b - a) if b > a else u
    return points[0][1] if x < points[0][0] else points[-1][1]


def build(clinical, meals):
    db = sqlite3.connect(clinical)
    keep = {i for i, d in db.execute("select userID, diagnosis from clinical") if d == "non-diabetic"}
    runs = collections.defaultdict(list)
    with open(meals, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            meal = r["Meal"].split()[0]
            value = r["GlucoseValue"].strip()
            if meal in MEALS and r["userID"] in keep and value.isdigit():
                runs[meal, r["userID"], r["Meal"]].append((datetime.datetime.fromisoformat(r["time"]), int(value)))
    people = collections.defaultdict(list)
    for (meal, who, _), v in runs.items():
        v.sort()
        start = v[0][0] + datetime.timedelta(minutes=30)
        p = [((t - start).total_seconds() / 60, g / MG_PER_MMOL) for t, g in v]
        if len(p) < 25 or p[-1][0] < 120:
            continue
        people[meal, who].append([at(p, x) for x in GRID])
    out = []
    for meal, name in MEALS.items():
        curves = [[statistics.fmean(c) for c in zip(*v)] for (m, _), v in sorted(people.items()) if m == meal]
        high = [max(c[6:]) for c in curves]
        print(f"{name}: {len(curves)} people, {sum(h > 7.8 for h in high)} above 7.8 mmol/L, {sum(h > 11.1 for h in high)} above 11.1 mmol/L, median of the own peaks {statistics.median(high):.2f}")
        for k, x in enumerate(GRID):
            v = [c[k] for c in curves]
            q = statistics.quantiles(v, n=4, method="inclusive")
            out.append([name, x, len(v), *(f"{z:.2f}" for z in (statistics.fmean(v), *q))])
    return out


def main():
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            data = f.read()
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == f"{hashlib.sha256(data).hexdigest()}  extract/meal-curves.csv\n"
        same = same and data.count(b"\n") == 1 + len(MEALS) * len(GRID)
        print("The extract is as the script wrote it." if same else "The extract differs from its checksum.")
        return 0 if same else 1
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(build(sys.argv[1], sys.argv[2]))
    data = buf.getvalue().encode("utf-8")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/meal-curves.csv\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
