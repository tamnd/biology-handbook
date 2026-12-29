"""Make extract/hundred-arms.csv: how much light the skin of a hundred people sends back.

Source: Cooksey, Allen and Tsai, data set 10.18434/M38597 of the National Institute of Standards and Technology of the USA, the file
with the reflectance of the skin of 100 people (ref cooksey2017). The file has 2.1 MB and stays out of the repository. Download it from
the page of the data set into an empty folder of its own.

What the script keeps: for each of the 100 people the average of the three measurements, at the wavelengths of the table that lie nearest
to 300, 320, ... 700 nm, and the mean over the visible range from 400 to 700 nm. The numbers of the people are those of the file and lead
to no name.

Run: python -I fetch.py path/to/downloaded/file
     writes the extract and SHA256SUMS here. It asks no server.
"""

import csv
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WHOLE = "ce9aac735d9d83b4b874b98d45f1ebda682cdc0e652f804efe00ab2fce0c25d9"
STEPS = range(300, 701, 20)

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != WHOLE:
    sys.exit("This is not the file that was read on 2026-12-29.")
rows = list(csv.reader(raw.decode("cp1252").splitlines()))
top = next(i for i, r in enumerate(rows) if r[0].startswith("Wavelength"))
cols = [j for j, name in enumerate(rows[top]) if name.strip() == "Average"]
who = [rows[top - 1][j - 3].split()[-1] for j in cols]
table = {int(r[0]): [float(r[j]) for j in cols] for r in rows[top + 1:] if r[0].strip().isdigit() and all(r[j] for j in cols)}
near = [min(table, key=lambda w, s=s: abs(w - s)) for s in STEPS]
seen = [w for w in table if 400 <= w <= 700]
assert len(cols) == 100 and len(set(who)) == 100

out = HERE / "extract" / "hundred-arms.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["person", *(f"r{n}" for n in near), "mean_400_700"])
    for k, name in enumerate(who):
        w.writerow([name, *(f"{table[n][k]:.4f}" for n in near), f"{sum(table[n][k] for n in seen) / len(seen):.4f}"])
(HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/hundred-arms.csv\n", encoding="utf-8")
print(len(who), "people,", len(near), "wavelengths:", *near)
