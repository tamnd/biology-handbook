"""Make extract/hours.csv: the mean body temperature of 16 men in bed for each hour of the day.

Source: Mendt and others 2021, npj Microgravity 7: 1 (ref mendt2021). The records lie at figshare, https://doi.org/10.6084/m9.figshare.12129534,
under CC BY 4.0. Each of the 32 files is one man on one day, with the rectal temperature at each minute. Day 7 is the file with _1 in its name, and
day 49 the file with _2. The extract holds means over the men and no row for a person.

Run: python -I fetch.py FOLDER
     FOLDER holds the 32 csv files of the archive, downloaded by hand into an empty folder. The script asks no server.
     It writes the extract and SHA256SUMS here.
"""

import csv
import hashlib
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DAY = {"1": 7, "2": 49}
hours = {}
for path in sorted(Path(sys.argv[1]).glob("*.csv")):
    day = DAY[path.stem[-1]]
    one = {}
    with path.open(encoding="latin1", newline="") as f:
        for row in list(csv.reader(f))[1:]:
            try:
                second, value = float(row[0]), float(row[1])
            except ValueError:
                continue
            if 35 < value < 39:  # a sensor that slipped out reads less
                one.setdefault(int(second // 3600) % 24, []).append(value)
    for hour, values in one.items():
        if len(values) >= 30:
            hours.setdefault((day, hour), []).append(statistics.mean(values))

out = HERE / "extract" / "hours.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["day_in_bed", "hour_begins", "men", "mean_celsius", "sd_celsius"])
    for (day, hour), values in sorted(hours.items()):
        w.writerow([day, hour, len(values), f"{statistics.mean(values):.2f}", f"{statistics.stdev(values):.2f}"])
(HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/hours.csv\n", encoding="utf-8")
