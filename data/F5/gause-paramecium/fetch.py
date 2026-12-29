"""Write the extract of the counts of two species of Paramecium, separate and together, and check it.

The rows were typed from the package gauseR of the R language, object `gause_1934_book_app_t03`, which repeats Table 3 of
the appendix of G. F. Gause, The Struggle for Existence (1934). Each number is the count of individuals in a sample of
0.5 cubic centimetres, a mean of several cultures of that treatment. Day 1 has no count.

Run: python3 fetch.py           writes extract/paramecium.csv and SHA256SUMS
     python3 fetch.py --check   checks the two files, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "paramecium.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

DAYS = [0, *range(2, 26)]
COUNTS = {
    ("aurelia", "separate"): (
        2, 14, 34, 56, 94, 189, 266, 330, 416, 507, 580, 610, 513,
        593, 557, 560, 522, 565, 517, 500, 585, 500, 495, 525, 510),
    ("caudatum", "separate"): (
        2, 10, 10, 11, 21, 56, 104, 137, 165, 194, 217, 199, 201,
        182, 192, 179, 190, 206, 209, 196, 195, 234, 210, 210, 180),
    ("aurelia", "together"): (
        2, 10, 21, 58, 92, 202, 163, 221, 293, 236, 303, 302, 340,
        387, 335, 363, 323, 358, 308, 350, 330, 350, 350, 330, 350),
    ("caudatum", "together"): (
        2, 10, 11, 29, 50, 88, 102, 124, 93, 80, 66, 83, 55,
        67, 52, 55, 40, 48, 47, 50, 40, 20, 20, 35, 20),
}


def text():
    lines = ["species,culture,day,individuals"]
    lines += [f"{s},{how},{day},{n}" for (s, how), row in COUNTS.items() for day, n in zip(DAYS, row, strict=True)]
    return "\n".join(lines) + "\n"


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/paramecium.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(data.count(b"\n") - 1, "rows in extract/paramecium.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
