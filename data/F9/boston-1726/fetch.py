"""Make extract/boston-1726.csv: the table of Zabdiel Boylston about the people he inoculated in 1721 and 1722, by age.

Source: Boylston, An Historical Account of the Small-Pox Inoculated in New England, London 1726, pages 39 to 41 (ref boylston1726).
Typed by hand from two machine readings of two scans, which agree or repair each other. The columns add up to the totals that the book
prints: 244 people of his own, 6 without effect and 6 who were suspected to have died of the inoculation. The rows are groups of ages.

Run: python -I fetch.py
     writes the extract and SHA256SUMS here. It asks no server.
"""

import csv
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROWS = [
    ["9 months to 2", 6, 0], ["2 to 5", 14, 0], ["5 to 10", 16, 0], ["10 to 15", 29, 0], ["15 to 20", 51, 1], ["20 to 30", 62, 1],
    ["30 to 40", 44, 1], ["40 to 50", 8, 0], ["50 to 60", 7, 2], ["60 to 67", 7, 1],
]
assert sum(r[1] for r in ROWS) == 244 and sum(r[2] for r in ROWS) == 6

out = HERE / "extract" / "boston-1726.csv"
with out.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["age_in_years", "inoculated", "suspected_to_have_died_of_it"])
    w.writerows(ROWS)
(HERE / "SHA256SUMS").write_text(f"{hashlib.sha256(out.read_bytes()).hexdigest()}  extract/boston-1726.csv\n", encoding="utf-8")
