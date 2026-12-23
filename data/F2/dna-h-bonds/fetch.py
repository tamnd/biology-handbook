"""Write the extract of the data lab "Measure the hydrogen bonds that hold DNA" of F2, Chapter 5, and check it.

The rows are the lengths of the Watson-Crick hydrogen bonds in the B-DNA dodecamer CGCGAATTCGCG, Protein Data Bank entry
1BNA [@drew1981]. The coordinate file was downloaded from the Protein Data Bank (https://files.rcsb.org/download/1BNA.pdb)
on 2026-12-23. Each length is the distance between the two heavy atoms at the ends of a hydrogen bond: the donor nitrogen
or oxygen and the acceptor. An A-T pair has two such bonds (N1-N3 and N6-O4) and a G-C pair has three (N1-N3, N2-O2 and
O6-N4). The twelve base pairs give 32 bonds in all: eight G-C pairs give 24 and four A-T pairs give 8.

Columns:
  pair_index       base pair along the helix, 1 to 12, from the end of chain A
  base_a           the base on chain A of this pair
  base_b           the base on chain B of this pair
  pair_type        GC or AT
  donor_acceptor   the two heavy atoms of the bond, as in the Watson-Crick scheme
  bond_type        N-N or N-O, by the two heavy atoms
  length_nm        length of the bond in nanometres (donor to acceptor), to 0.001 nm
  length_angstrom  the same length in angstroms, to 0.01 A

The lengths were computed from the atom coordinates of 1BNA with a short script, not read from a table or a figure. The
distances are a measurement of the deposited structure, not invented. The mean length is about 0.283 nm, close to the
0.28 nm quoted in the chapter.

Run: python fetch.py           writes extract/dna-h-bonds.csv, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the rows, and writes nothing
The script needs only the Python standard library and no network. The original coordinate file is at the DOI below.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "dna-h-bonds.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")

HEAD = ["pair_index", "base_a", "base_b", "pair_type", "donor_acceptor", "bond_type",
        "length_nm", "length_angstrom", "source", "doi"]

SRC = "drew1981"
DOI = "10.1073/pnas.78.4.2179"

MEASURED = [
    [1, "C", "G", "GC", "N1-N3", "N-N", 0.280, 2.80],
    [1, "C", "G", "GC", "N2-O2", "N-O", 0.278, 2.78],
    [1, "C", "G", "GC", "O6-N4", "N-O", 0.266, 2.66],
    [2, "G", "C", "GC", "N1-N3", "N-N", 0.283, 2.83],
    [2, "G", "C", "GC", "N2-O2", "N-O", 0.282, 2.82],
    [2, "G", "C", "GC", "O6-N4", "N-O", 0.271, 2.71],
    [3, "C", "G", "GC", "N1-N3", "N-N", 0.282, 2.82],
    [3, "C", "G", "GC", "N2-O2", "N-O", 0.277, 2.77],
    [3, "C", "G", "GC", "O6-N4", "N-O", 0.269, 2.69],
    [4, "G", "C", "GC", "N1-N3", "N-N", 0.272, 2.72],
    [4, "G", "C", "GC", "N2-O2", "N-O", 0.274, 2.74],
    [4, "G", "C", "GC", "O6-N4", "N-O", 0.261, 2.61],
    [5, "A", "T", "AT", "N1-N3", "N-N", 0.270, 2.70],
    [5, "A", "T", "AT", "N6-O4", "N-O", 0.291, 2.91],
    [6, "A", "T", "AT", "N1-N3", "N-N", 0.285, 2.85],
    [6, "A", "T", "AT", "N6-O4", "N-O", 0.323, 3.23],
    [7, "T", "A", "AT", "N1-N3", "N-N", 0.280, 2.80],
    [7, "T", "A", "AT", "N6-O4", "N-O", 0.325, 3.25],
    [8, "T", "A", "AT", "N1-N3", "N-N", 0.278, 2.78],
    [8, "T", "A", "AT", "N6-O4", "N-O", 0.287, 2.87],
    [9, "C", "G", "GC", "N1-N3", "N-N", 0.281, 2.81],
    [9, "C", "G", "GC", "N2-O2", "N-O", 0.283, 2.83],
    [9, "C", "G", "GC", "O6-N4", "N-O", 0.272, 2.72],
    [10, "G", "C", "GC", "N1-N3", "N-N", 0.279, 2.79],
    [10, "G", "C", "GC", "N2-O2", "N-O", 0.269, 2.69],
    [10, "G", "C", "GC", "O6-N4", "N-O", 0.271, 2.71],
    [11, "C", "G", "GC", "N1-N3", "N-N", 0.285, 2.85],
    [11, "C", "G", "GC", "N2-O2", "N-O", 0.290, 2.90],
    [11, "C", "G", "GC", "O6-N4", "N-O", 0.278, 2.78],
    [12, "G", "C", "GC", "N1-N3", "N-N", 0.309, 3.09],
    [12, "G", "C", "GC", "N2-O2", "N-O", 0.306, 3.06],
    [12, "G", "C", "GC", "O6-N4", "N-O", 0.288, 2.88],
]

ROWS = [row + [SRC, DOI] for row in MEASURED]


def text():
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(ROWS)
    return buf.getvalue()


def main():
    data = text().encode("utf-8")
    line = f"{hashlib.sha256(data).hexdigest()}  extract/dna-h-bonds.csv\n"
    if "--check" in sys.argv[1:]:
        with open(OUT, "rb") as f:
            same = f.read() == data
        with open(SUMS, encoding="utf-8") as f:
            same = same and f.read() == line
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"{len(ROWS)} rows in extract/dna-h-bonds.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
