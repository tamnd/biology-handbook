"""Write the extracts of the data set "The bases of eleven kinds of living thing" of G2, Chapter 2, and check them.

The rows are numbers that Erwin Chargaff printed in 1950 [@chargaff1950] and 1951 [@chargaff1951]. They were read on
2026-12-29 from a textbook that prints both tables again as a problem [@nelson2013], not from the two papers themselves.

extract/ratios.csv    the paper of 1951: molar ratios of the bases in DNA
  source              the living thing, as the table names it
  a_to_g, t_to_c      the two ratios that differ from one living thing to another
  a_to_t, g_to_c      the two ratios that stay near 1
  purine_to_pyrimidine   A and G together to T and C together
extract/amounts.csv   the paper of 1950: moles of each base for each mole of phosphate in the sample
  source, sample      the living thing, and the tissue or the number of the preparation
  adenine, guanine, cytosine, thymine   the four amounts
  recovery            their sum as printed; it is below 1 because some of the bases are lost on the way

Run: python fetch.py           writes the two files of extract/, then SHA256SUMS
     python fetch.py --check   checks the files against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

RATIOS = """ox,1.29,1.43,1.04,1.00,1.1
human,1.56,1.75,1.00,1.00,1.0
hen,1.45,1.29,1.06,0.91,0.99
salmon,1.43,1.43,1.02,1.02,1.02
wheat,1.22,1.18,1.00,0.97,0.99
yeast,1.67,1.92,1.03,1.20,1.0
Haemophilus influenzae type c,1.74,1.54,1.07,0.91,1.0
Escherichia coli K-12,1.05,0.95,1.09,0.99,1.0
avian tubercle bacillus,0.4,0.4,1.09,1.08,1.1
Serratia marcescens,0.7,0.7,0.95,0.86,0.9
Bacillus schatz,0.7,0.6,1.12,0.89,1.0"""

AMOUNTS = """human,sperm 1,0.29,0.18,0.18,0.31,0.96
human,sperm 2,0.27,0.17,0.18,0.30,0.92
human,thymus,0.28,0.19,0.16,0.28,0.91
ox,thymus 1,0.26,0.21,0.16,0.25,0.88
ox,thymus 2,0.28,0.24,0.18,0.24,0.94
ox,thymus 3,0.30,0.22,0.17,0.25,0.94
ox,spleen 1,0.25,0.20,0.15,0.24,0.84
ox,spleen 2,0.26,0.21,0.17,0.24,0.88
yeast,1,0.24,0.14,0.13,0.25,0.76
yeast,2,0.30,0.18,0.15,0.29,0.92
avian tubercle bacillus,1,0.12,0.28,0.26,0.11,0.77"""


def tables():
    ratios = [["source", "a_to_g", "t_to_c", "a_to_t", "g_to_c", "purine_to_pyrimidine"]]
    amounts = [["source", "sample", "adenine", "guanine", "cytosine", "thymine", "recovery"]]
    return {"extract/amounts.csv": amounts + [line.split(",") for line in AMOUNTS.splitlines()],
            "extract/ratios.csv": ratios + [line.split(",") for line in RATIOS.splitlines()]}


def text(rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(rows)
    return buf.getvalue().encode("utf-8")


def main():
    files = {name: text(rows) for name, rows in tables().items()}
    sums = "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in files.items())
    if "--check" in sys.argv[1:]:
        same = True
        for name, data in files.items():
            with open(os.path.join(HERE, name), "rb") as f:
                same = same and f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == sums
        print("The extracts are as the script writes them." if same else "The extracts differ from the script.")
        return 0 if same else 1
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, data in files.items():
        with open(os.path.join(HERE, name), "wb") as f:
            f.write(data)
        print(f"{data.count(10) - 1} rows in {name}")
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    return 0


if __name__ == "__main__":
    sys.exit(main())
