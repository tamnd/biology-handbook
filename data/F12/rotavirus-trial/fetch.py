"""Make extract/rotavirus-trial.csv: the counts of a vaccine trial in Bangladesh and Viet Nam.

Source: the abstract of Zaman and others 2010, The Lancet 376: 615 to 623 (ref zaman2010), read at Europe PMC. The eight numbers are
typed by hand, because the paper has no data file. They are totals of groups, and no row stands for a person.

Run: python -I fetch.py
     writes the extract and SHA256SUMS here. It asks no server.
"""

import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROWS = [
    ["severe rotavirus illness, from 14 days after the third dose, about 500 days", "vaccine", 991, 38],
    ["severe rotavirus illness, from 14 days after the third dose, about 500 days", "placebo", 978, 71],
    ["serious event of any kind within 14 days of a dose", "vaccine", 1017, 25],
    ["serious event of any kind within 14 days of a dose", "placebo", 1018, 20],
]

out = HERE / "extract" / "rotavirus-trial.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["what_was_counted", "group", "babies", "babies_with_it"])
    w.writerows(ROWS)
(HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/rotavirus-trial.csv\n", encoding="utf-8")
for what, group, n, k in ROWS:
    print(f"{group}: {k} of {n} = {100 * k / n:.2f} of 100, {what}")
