"""Write the six tables of the data set `M2/fuels-of-the-body` of M2, Chapter 15, and check them.

The numbers were typed from the papers in the column `source` (keys of refs/), read on 2026-12-29. The papers of 1966, 1967
and 1969 are free to read as pictures of pages at PubMed Central, so there is no table to download. Two tables were read
from a printed figure by measuring its picture, and their column `how` says so: `meal.csv` and `nitrogen.csv`.

- meal.csv: glucose, insulin, glucagon and fatty acids in the blood for 4 hours after a drinkable meal, 28 people.
  `low` and `high` are the 2.5th and the 97.5th percentile. An empty `low` could not be told apart from the axis.
- first-week.csv: six healthy men, 12 to 180 hours after their last meal, mean and standard error.
- five-weeks.csv: eleven patients in hospital, day 0 to day 35 to 38 without food, mean and standard error.
- nitrogen.csv: nitrogen in the urine of one patient for each day.
- brain.csv: what the brain of three patients took from the blood after five to six weeks.
- work.csv: the fuels of eight cyclists at three levels of effort.

Run: python fetch.py           writes the files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against the script and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

MINUTES = [0, 15, 30, 45, 60, 90, 120, 150, 180, 210, 240]
MEAL = {  # median, low, high
    ("glucose", "mmol/L"): (
        [5.3, 6.2, 6.3, 6.2, 5.0, 5.0, 5.1, 5.0, 5.0, 5.0, 5.1],
        [4.5, 5.0, 4.6, 3.7, 2.8, 2.8, 3.4, 3.7, 4.2, 4.2, 4.3],
        [6.3, 7.4, 9.2, 8.6, 7.9, 7.9, 6.4, 6.1, 6.0, 5.6, 5.6]),
    ("insulin", "pmol/L"): (
        [45, 170, 370, 365, 250, 145, 105, 45, 40, 30, 30],
        [20, 70, 105, 145, 125, 35, 15, "", "", "", ""],
        [170, 750, 1520, 1330, 1090, 1030, 650, 300, 125, 110, 90]),
    ("glucagon", "pmol/L"): (
        [22, 36, 28, 28, 28, 23, 28, 30, 27, 23, 27],
        [7, 5, 7, 11, 10, 7, 9, 6, 8, 6, 11],
        [49, 62, 77, 69, 68, 79, 100, 54, 60, 65, 81]),
    ("fatty acids", "mmol/L"): (
        [0.36, 0.28, 0.17, 0.11, 0.08, 0.06, 0.08, 0.12, 0.18, 0.32, 0.44],
        [0.10, 0.08, 0.05, 0.04, 0.04, 0.04, 0.04, 0.03, 0.07, 0.08, 0.07],
        [1.02, 0.62, 0.50, 0.38, 0.31, 0.23, 0.25, 0.58, 0.82, 0.74, 0.95]),
}

HOURS = [12, 36, 60, 84, 108, 132, 156, 180]
WEEK = {
    ("glucose", "mg/100 mL plasma"): ([84, 73, 68, 65, 66, 62, 64, 63], [1, 2, 2, 1, 1, 2, 1, 1]),
    ("fatty acids", "mmol/L"): (
        [0.42, 0.82, 1.04, 1.15, 1.27, 1.18, 1.19, 1.88], [0.04, 0.08, 0.07, 0.11, 0.07, 0.05, 0.05, 0.05]),
    ("acetoacetate", "mmol/L"): (
        [0.013, 0.16, 0.51, 0.65, 0.77, 0.85, 0.95, 1.09], [0.003, 0.03, 0.07, 0.10, 0.09, 0.08, 0.08, 0.11]),
    ("3-hydroxybutyrate", "mmol/L"): (
        [0.016, 0.39, 1.64, 2.24, 2.87, 3.13, 3.58, 4.23], [0.001, 0.11, 0.14, 0.12, 0.23, 0.24, 0.26, 0.34]),
    ("insulin", "microunits/mL"): (
        [15.2, 9.2, 8.0, 7.7, 8.6, 7.7, 7.7, 8.3], [2.3, 0.8, 0.7, 0.4, 0.8, 0.6, 0.5, 1.0]),
    ("nitrogen in urine", "g/m2/day"): (
        [6.4, 5.9, 6.1, 7.2, 6.6, 6.3, 5.7, 5.5], [0.32, 0.25, 0.43, 0.28, 0.35, 0.37, 0.35, 0.30]),
}

DAYS = [0, 3, 10, 17, 24, 31, "35-38"]
LONG = {
    ("glucose", "mmol/L blood"): (
        [4.79, 3.63, 3.79, 3.76, 3.76, 3.78, 3.70], [0.20, 0.26, 0.27, 0.19, 0.19, 0.18, 0.18]),
    ("fatty acids", "mmol/L"): (
        [0.71, 1.25, 1.36, 1.46, 1.55, 1.48, 1.60], [0.05, 0.09, 0.11, 0.12, 0.13, 0.09, 0.14]),
    ("acetoacetate", "mmol/L"): (
        [0.03, 0.41, 1.00, 1.12, 1.27, 1.37, 1.34], [0.01, 0.06, 0.11, 0.11, 0.11, 0.13, 0.14]),
    ("3-hydroxybutyrate", "mmol/L"): (
        [0.07, 1.21, 4.30, 5.10, 5.78, 5.84, 5.85], [0.01, 0.19, 0.40, 0.26, 0.27, 0.39, 0.38]),
    ("insulin", "microunits/mL"): ([37, 20, 20, 17, 13, 17, 14], [7, 5, 3, 4, 3, 3, 2]),
}

NITROGEN = [  # days -6 to 0 with food, then days 1 to 38 without
    28.0, 24.1, 21.5, 22.5, 25.0, 23.7, 16.3, 12.9, 13.4, 11.0, 12.1, 11.8, 10.8, 10.0, 9.4, 8.8, 9.9, 9.0, 8.7, 8.9, 7.7,
    7.2, 7.6, 7.8, 6.8, 6.2, 6.1, 5.8, 5.7, 5.4, 5.2, 5.2, 4.9, 4.5, 4.4, 4.4, 4.2, 4.5, 4.1, 3.6, 4.0, 3.9, 3.9, 4.6, 4.3]

BRAIN = [  # difference between arterial blood and the blood that leaves the brain, mmol/L; oxygen that burning it needs
    ["glucose", 0.26, 0.02, 0.87, "less the lactate and pyruvate that the brain gave back"],
    ["3-hydroxybutyrate", 0.34, 0.06, 1.53, ""],
    ["acetoacetate", 0.06, 0.01, 0.24, ""],
    ["amino acids", 0.09, 0.03, 0.42, "measured as amino nitrogen"],
    ["oxygen", 2.96, 0.34, "", "measured use of oxygen; the four fuels need 3.06"],
]

WORK = [  # percent of Wmax: g/min, standard error, percent of the energy
    [40, "fatty acids of the blood", 0.39, 0.04, 31], [40, "other fat", 0.29, 0.05, 24],
    [40, "glucose of the blood", 0.33, 0.03, 10], [40, "glycogen of the muscles", 1.11, 0.12, 35],
    [55, "fatty acids of the blood", 0.41, 0.04, 25], [55, "other fat", 0.39, 0.03, 24],
    [55, "glucose of the blood", 0.51, 0.03, 13], [55, "glycogen of the muscles", 1.53, 0.13, 38],
    [75, "fatty acids of the blood", 0.31, 0.02, 15], [75, "other fat", 0.20, 0.04, 9],
    [75, "glucose of the blood", 0.90, 0.06, 18], [75, "glycogen of the muscles", 3.00, 0.10, 58],
]


def series(table, times):
    return [[t, name, unit, m, s] for (name, unit), (mean, sem) in table.items() for t, m, s in zip(times, mean, sem)]


def tables():
    figure = "read from the figure"
    return {
        "meal.csv": [["minutes", "quantity", "unit", "median", "low", "high", "n", "source", "how"]] + [
            [t, name, unit, m, a, b, 28, "meek2021", figure]
            for (name, unit), (mid, low, high) in MEAL.items() for t, m, a, b in zip(MINUTES, mid, low, high)],
        "first-week.csv": [["hours", "quantity", "unit", "mean", "sem", "n", "source"]] + [
            r + [6, "cahill1966"] for r in series(WEEK, HOURS)],
        "five-weeks.csv": [["day", "quantity", "unit", "mean", "sem", "n", "source"]] + [
            r + [11, "owen1969"] for r in series(LONG, DAYS)],
        "nitrogen.csv": [["day", "g_per_day", "food", "n", "source", "how"]] + [
            [k - 6, g, "yes" if k < 7 else "no", 1, "owen1969", figure] for k, g in enumerate(NITROGEN)],
        "brain.csv": [["substance", "taken_mmol_per_l", "se", "oxygen_mmol_per_l", "n", "source", "note"]] + [
            r[:4] + [3, "owen1967", r[4]] for r in BRAIN],
        "work.csv": [["percent_of_wmax", "fuel", "g_per_min", "sem", "percent_of_energy", "n", "source"]] + [
            r + [8, "vanloon2001"] for r in WORK],
    }


def text(rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    files = {name: text(rows) for name, rows in tables().items()}
    sums = "".join(f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n" for name, data in sorted(files.items()))
    if "--check" in sys.argv[1:]:
        same = True
        for name, data in files.items():
            with open(os.path.join(HERE, "extract", name), "rb") as f:
                same = same and f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == sums
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, data in files.items():
        with open(os.path.join(HERE, "extract", name), "wb") as f:
            f.write(data)
        print(f"{data.count(bytes([10])) - 1} rows in extract/{name}")
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
