"""Write the table of tigers and prey of L1, Chapter 15, and check it.

The rows were typed from the tables of karanth2004 (PNAS 101:4854), opened in December 2026: hoofed animals for each square
kilometre with the standard error, and tigers for each 100 square kilometres with the standard error. `fitted` is 0 for the
two sites that the authors left out of the fit before they made it.

Run: python fetch.py           writes the extract, then SHA256SUMS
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

ROWS = [("Melghat", 5.3, 0.76, 6.67, 1.85, 1), ("Tadoba", 13.1, 1.41, 3.27, 0.59, 1),
        ("Pench-MR", 16.2, 2.72, 7.29, 2.54, 1), ("Bhadra", 16.8, 1.75, 3.42, 0.84, 1),
        ("Panna", 30.9, 1.49, 6.94, 3.23, 1), ("Bandipur", 35.2, 7.55, 11.97, 3.71, 1),
        ("Nagarahole", 56.1, 3.95, 11.92, 1.71, 1), ("Kanha", 57.3, 4.07, 11.70, 1.93, 1),
        ("Kaziranga", 58.1, 6.51, 16.76, 2.96, 0), ("Ranthambore", 60.6, 3.44, 11.46, 4.20, 1),
        ("Pench-MP", 63.8, 3.14, 4.94, 1.37, 0)]

FILES = {"extract/sites.csv": (["site", "prey", "prey_se", "tigers", "tigers_se", "fitted"], ROWS)}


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
