"""Write the extract of the experiment of 1962 with alanine on the transfer RNA for cysteine, G2, Chapter 8, and check it.

The rows are counts of radioactive decay in each minute, typed from Tables 1 to 3 of Chapeville and others [@chapeville1962].
The parts came from Escherichia coli, and the label was carbon-14 in the amino acid.

extract/counts.csv
  table     number of the table in the paper
  sample    phe, cys, ala: the amino acid on its own transfer RNA; swapped: cysteine on its transfer RNA, treated with nickel;
            phe-nickel: phenylalanine on its transfer RNA, treated in the same way as a control
  message   none, U (made of U) or UG (made of U and G in random order)
  measured  input: what was put in; protein: all label in the new protein; cysteine, alanine: label found as this amino acid
            in the protein after it was taken apart (cysteine was weighed out as cysteic acid)
  cpm       counts each minute

Table 3 gives the input of the swapped sample as 3,500 of cysteine and 6,500 of alanine, for the nickel changed only a part.

Run: python fetch.py           writes extract/counts.csv, then SHA256SUMS
     python fetch.py --check   checks the file against the rows and SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network. The paper is at https://doi.org/10.1073/pnas.48.6.1086.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")

ROWS = [
    (1, "phe", "none", "input", 1295),
    (1, "phe", "none", "protein", 108),
    (1, "phe", "U", "protein", 775),
    (1, "phe-nickel", "none", "input", 1280),
    (1, "phe-nickel", "none", "protein", 111),
    (1, "phe-nickel", "U", "protein", 782),
    (2, "cys", "none", "input", 1800),
    (2, "cys", "none", "protein", 162),
    (2, "cys", "UG", "protein", 508),
    (2, "ala", "none", "input", 2800),
    (2, "ala", "none", "protein", 158),
    (2, "ala", "UG", "protein", 169),
    (2, "swapped", "none", "input", 1490),
    (2, "swapped", "none", "protein", 67),
    (2, "swapped", "UG", "protein", 527),
    (3, "cys", "UG", "input", 9000),
    (3, "cys", "UG", "protein", 3050),
    (3, "cys", "UG", "cysteine", 2835),
    (3, "cys", "UG", "alanine", 83),
    (3, "swapped", "UG", "input", 10000),
    (3, "swapped", "UG", "protein", 3290),
    (3, "swapped", "UG", "cysteine", 990),
    (3, "swapped", "UG", "alanine", 2020),
]


def table():
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(["table", "sample", "message", "measured", "cpm"])
    out.writerows(ROWS)
    return buf.getvalue().encode("utf-8")


def main():
    data = table()
    path = os.path.join(HERE, "extract", "counts.csv")
    sums = f"{hashlib.sha256(data).hexdigest()}  extract/counts.csv\n"
    if "--check" in sys.argv[1:]:
        with open(path, "rb") as f, open(SUMS, encoding="utf-8") as g:
            same = f.read() == data and g.read() == sums
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(sums)
    print(f"{data.count(10) - 1} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
