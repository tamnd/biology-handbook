"""Make extract/corrected.csv and extract/printed-then.csv: the number of bowhead whales of the western Arctic, 1977 to 2019.

corrected.csv: Table 1 of the stock assessment of NOAA (ref young2026), typed by hand: the year of the count, the estimate, its
coefficient of variation (CV) and the method. The columns low95 and high95 are not in the source. This script calculates them for
a lognormal error: s = sqrt(ln(1 + CV^2)), low = N exp(-1.96 s), high = N exp(1.96 s).

printed-then.csv: the estimates as they stood at the time, typed by hand from the text of Albert 2000 (ref albert2000), pages 266
to 273. The column year is the year when the value was accepted. For 2,264 it is the spring of the count, 1978.

Run: python -I fetch.py          writes the two extracts and SHA256SUMS
     python -I fetch.py TEXT     also looks for each number of Table 1 in TEXT, the file that `pdftotext -layout` makes from
                                 the PDF of the report (address in SOURCE), kept in an empty folder outside this repository
"""

import csv
import hashlib
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = "https://www.fisheries.noaa.gov/s3/2026-04/bowhead_whale_westernarctic_apr2026.pdf"
SOURCE_SHA256 = "455d7f138cfd94726ed08903f3839ff9252cb69994b1baaee646c537da17f192"

CORRECTED = [
    (1978, 4765, "0.305", "ice"), (1980, 3885, "0.343", "ice"), (1981, 4467, "0.273", "ice"), (1982, 7395, "0.281", "ice"),
    (1983, 6573, "0.345", "ice"), (1985, 5762, "0.253", "ice"), (1986, 8917, "0.215", "ice"), (1987, 5298, "0.327", "ice"),
    (1988, 6928, "0.12", "ice"), (1993, 8167, "0.017", "ice"), (2001, 10545, "0.128", "ice"), (2004, 12631, "0.244", "aerial"),
    (2011, 16820, "0.052", "ice"), (2011, 27133, "0.217", "aerial"), (2019, 14025, "0.228", "ice"),
    (2019, 17175, "0.237", "aerial"),
]
THEN = [(1977, 1300), (1978, 2264), (1985, 4417), (1987, 7200), (1988, 7800), (1996, 8200)]


def write(name, head, rows):
    path = HERE / "extract" / name
    path.parent.mkdir(exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    return path


def main():
    if len(sys.argv) > 1:
        text = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
        missing = [r for r in CORRECTED if f"{r[1]:,}" not in text or f"({r[2]})" not in text]
        print("not found in the text:", missing or "nothing")
    rows = []
    for year, n, cv, method in CORRECTED:
        s = math.sqrt(math.log(1 + float(cv) ** 2))
        rows.append([year, n, cv, method, round(n * math.exp(-1.96 * s)), round(n * math.exp(1.96 * s))])
    paths = [write("corrected.csv", ["year", "estimate", "cv", "method", "low95", "high95"], rows),
             write("printed-then.csv", ["year", "estimate"], THEN)]
    with (HERE / "SHA256SUMS").open("w", encoding="utf-8") as f:
        f.write(f"{SOURCE_SHA256}  bowhead_whale_westernarctic_apr2026.pdf\n")
        for path in paths:
            f.write(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  extract/{path.name}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
