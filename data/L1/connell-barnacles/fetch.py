"""Write the extract of the barnacle tables of L1, Chapter 8, and check it.

The rows were typed from the printed tables I, II, VI and VII of connell1961 (Ecology 42:710-723), opened in
December 2026 as a scan of the journal and checked against the images of the pages. `chthamalus` is the barnacle that
Connell called Chthamalus stellatus, `balanus` the one that is now called Semibalanus balanoides.

Run: python fetch.py           writes the files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

# area, level in feet from mid-tide level, percent of the time under water
LEVELS = [("MHWS", 4.9, 4), ("1", 4.2, 9), ("2", 3.5, 16), ("MHWN", 3.1, 21), ("3a", 2.2, 30), ("3b", 2.2, 30), ("4", 1.4, 38),
          ("5", 1.4, 38), ("6", 1.0, 42), ("7a", 0.7, 44), ("7b", 0.7, 44), ("11a", 0.0, 50), ("11b", 0.0, 50), ("12a", 0.0, 100),
          ("12b", 0.0, 100), ("13a", -1.0, 58), ("13b", -1.0, 58), ("14a", -2.5, 71), ("14b", -2.5, 71), ("MLWN", -3.0, 77),
          ("MLWS", -5.1, 96)]

# area, number at the start, deaths in the next year, percent of the deaths by cause: smothered, undercut or lifted, other
# crowding by Balanus, unknown. The portions where Balanus was left.
CAUSES = [("2", 28, 1, 0, 0, 0, 100), ("3a", 111, 81, 61, 6, 10, 23), ("3b", 47, 42, 57, 5, 2, 36), ("4", 34, 14, 21, 14, 0, 65),
          ("5", 43, 35, 11, 11, 3, 75), ("6", 27, 11, 9, 0, 0, 91), ("7a", 42, 38, 21, 16, 53, 10), ("7b", 51, 42, 24, 10, 10, 56),
          ("11a", 21, 13, 54, 8, 0, 38), ("11b", 10, 5, 40, 0, 0, 60), ("12a", 60, 57, 19, 33, 7, 41), ("12b", 39, 34, 9, 18, 3, 70),
          ("13a", 71, 70, 19, 24, 3, 54), ("13b", 69, 62, 18, 8, 3, 71), ("14a", 22, 21, 24, 42, 10, 24), ("14b", 9, 9, 0, 0, 0, 100)]

# area, level in feet, cage against whelks (yes or no), with Balanus: percent dead in a year and number at the start, without
# Balanus: the same. Young Chthamalus. The first row of area 12 was followed for 10 months and multiplied by 1.2 in the paper.
DEATHS = [("3a", 2.2, "yes", 73, 112, 25, 96), ("7a", 0.7, "yes", 90, 42, 47, 40), ("11a", 0.0, "yes", 62, 21, 28, 18),
          ("12a", 0.0, "yes", 100, 60, 53, 50), ("13a", -1.0, "yes", 98, 72, 9, 77), ("3b", 2.2, "no", 89, 47, 6, 50),
          ("7b", 0.7, "no", 82, 51, 23, 47), ("11b", 0.0, "no", 50, 10, 25, 16), ("12b", 0.0, "no", 87, 39, 59, 32),
          ("13b", -1.0, "no", 90, 69, 35, 51)]

# area, undisturbed: number, mean diameter in mm, percent with larvae; Balanus removed: the same. June 1955.
SIZES = [("3a", 18, 3.5, 61, 50, 4.1, 65), ("4", 16, 2.3, 81, 37, 3.7, 100), ("5", 7, 3.3, 70, 13, 4.0, 100),
         ("6", 13, 2.8, 100, 14, 4.1, 100), ("7a and 7b", 10, 3.5, 70, 23, 4.3, 81)]


FILES = {
    "extract/levels.csv": (["area", "feet_from_mid_tide", "percent_time_under_water"], LEVELS),
    "extract/causes.csv": (["area", "start", "deaths", "smothered", "undercut", "other_crowding", "unknown"], CAUSES),
    "extract/deaths.csv": (["area", "feet_from_mid_tide", "cage", "with_percent", "with_n", "without_percent", "without_n"], DEATHS),
    "extract/sizes.csv": (["area", "with_n", "with_mm", "with_percent_larvae", "without_n", "without_mm", "without_percent_larvae"], SIZES),
}


def text(head, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(head)
    out.writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    data = {name: text(*spec) for name, spec in FILES.items()}
    sums = "".join(f"{hashlib.sha256(b).hexdigest()}  {name}\n" for name, b in data.items())
    if "--check" in sys.argv[1:]:
        same = open(SUMS, encoding="utf-8").read() == sums
        for name, b in data.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == b
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, b in data.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(b)
        print(name)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
