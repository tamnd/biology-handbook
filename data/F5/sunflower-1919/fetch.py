"""Write the extract of the data set of F5, Chapter 16: the mean height of 58 sunflowers in the summer that Reed and Holland
describe, and a small model file with their curve.

The numbers were copied by hand from Table 1 (page 136) and Table 2 (page 140) of the paper [@reed1919]. The paper was read
at PubMed Central, record PMC1091551, on 2026-12-29. Check: the column `increase_cm` is printed in the paper too, and each
mean height is the one before it plus the increase, from 10 cm at the start.

Columns of extract/heights.csv:
  day               days since the plants were marked with ink, 10 cm below the tip
  mean_height_cm    mean height above the mark plus those 10 cm, of 58 plants, as printed in Table 1
  probable_error_cm probable error of the mean, as printed (half of all errors are expected to be smaller)
  sd_cm             standard deviation of the 58 heights, as printed
  increase_cm       growth in the seven days before, as printed
  calculated_cm     the height that the authors calculated from their curve, Table 2

extract/sunflower-model.xml is the model of the chapter in SBML, Level 3 Version 1, written for the handbook.

Run: python fetch.py           writes extract/heights.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
FILES = ("heights.csv", "sunflower-model.xml")
HEAD = ["day", "mean_height_cm", "probable_error_cm", "sd_cm", "increase_cm", "calculated_cm"]
ROWS = [
    ("7", "17.93", "0.14", "1.62", "7.93", "17.05"),
    ("14", "36.36", "0.43", "4.83", "18.43", "31.43"),
    ("21", "67.76", "0.78", "8.93", "31.40", "55.35"),
    ("28", "98.10", "1.38", "15.60", "30.34", "90.09"),
    ("35", "131.00", "1.73", "19.52", "32.90", "132.21"),
    ("42", "169.50", "2.21", "25.00", "38.50", "173.06"),
    ("49", "205.50", "2.92", "33.00", "36.00", "205.64"),
    ("56", "228.30", "3.41", "38.47", "22.80", "227.01"),
    ("63", "247.10", "3.80", "42.92", "18.80", "239.74"),
    ("70", "250.50", "3.76", "42.48", "3.40", "246.87"),
    ("77", "253.80", "3.99", "45.06", "3.30", "250.56"),
    ("84", "254.50", "3.89", "43.90", "0.70", "252.46"),
]


def text():
    height = 10.0
    for row in ROWS:
        height += float(row[4])
        if abs(height - float(row[1])) > 0.005:
            raise SystemExit(f"day {row[0]}: the increase does not lead to the height")
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    path = os.path.join(HERE, "extract", FILES[0])
    check = "--check" in sys.argv[1:]
    if not check:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    line = ""
    for name in FILES:
        with open(os.path.join(HERE, "extract", name), "rb") as f:
            got = f.read()
        if name == FILES[0] and got != data:
            print("The extract differs from the script.")
            return 1
        line += f"{hashlib.sha256(got).hexdigest()}  extract/{name}\n"
    if check:
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from SHA256SUMS.")
        return 0 if same else 1
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(ROWS)} rows in extract/heights.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
