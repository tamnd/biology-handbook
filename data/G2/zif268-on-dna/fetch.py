"""Write the extract of three zinc fingers on DNA (G2, Chapter 11), and check it.

The rows are coordinates of entry 1AAY of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0)
[@elrod1996]. The coordinate file was downloaded from https://files.rcsb.org/download/1AAY.pdb on 2026-12-29.

extract/atoms.csv, one row for each atom that a figure of the chapter uses
  chain      A is the protein; B is the DNA strand AGCGTGGGCGT, C is its partner TACGCCCACGC; Z marks the three zinc ions
  number     residue number in the entry
  residue    three-letter name of the amino acid, the base A, C, G, T, or ZN
  atom       name of the atom in the entry
  x, y, z    position in angstroms

Kept: the alpha carbons of the protein, the atoms of the side chains that end on a base (ARG 118, 124, 146, 174, 180 and HIS 149),
the zinc ions, and all atoms of the DNA except the two free oxygens of each phosphate.

Run: python fetch.py 1AAY.pdb   writes extract/ and SHA256SUMS
     python fetch.py --check    checks the file of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract" / "atoms.csv"
SUMS = HERE / "SHA256SUMS"
ROWS = 534
SIDE = {118, 124, 146, 149, 174, 180}


def main():
    if "--check" in sys.argv[1:]:
        data = OUT.read_bytes()
        good = SUMS.read_text(encoding="utf-8").split()[0] == hashlib.sha256(data).hexdigest() and data.count(b"\n") - 1 == ROWS
        print(f"The extract has its checksum and {ROWS} rows." if good else "The extract differs from the script.")
        return 0 if good else 1
    rows = []
    for line in Path(sys.argv[1]).read_text(encoding="ascii").splitlines():
        if line[:6].strip() not in ("ATOM", "HETATM") or line[16] not in " A":
            continue
        name, res, chain, num = line[12:16].strip(), line[17:20].strip(), line[21], int(line[22:26])
        if res == "ZN":
            chain = "Z"
        elif chain == "A" and res in ("HOH", "DOD"):
            continue
        elif chain == "A":
            if name != "CA" and not (num in SIDE and name not in ("N", "C", "O")):
                continue
        elif chain in "BC" and res in ("DA", "DC", "DG", "DT"):
            res = res[1]
            if name in ("OP1", "OP2", "O1P", "O2P"):
                continue
        else:
            continue
        rows.append([chain, num, res, name] + [f"{float(line[a:b]):.3f}" for a, b in ((30, 38), (38, 46), (46, 54))])
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow("chain number residue atom x y z".split())
        w.writerows(rows)
    SUMS.write_text(f"{hashlib.sha256(OUT.read_bytes()).hexdigest()}  extract/atoms.csv\n", encoding="utf-8")
    print(len(rows), "rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
