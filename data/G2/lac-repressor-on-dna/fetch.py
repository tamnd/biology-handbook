"""Write the extract of the lac repressor on DNA (G2, Chapter 10), and check it.

The rows are coordinates of entry 1LBG of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0)
[@lewis1996]. The coordinate file was downloaded from https://files.rcsb.org/download/1LBG.pdb on 2026-12-29.

extract/trace.csv, one row for each residue
  chain      A, B, C, D are the four protein chains; E with F and G with H are the two pieces of DNA
  number     residue number in the entry
  residue    three-letter name of the amino acid, or the base A, C, G, T
  x, y, z    position in angstroms of the alpha carbon (protein) or of C1' (DNA)
  px, py, pz position in angstroms of the phosphorus (DNA; empty for protein and for the first nucleotide of a strand)

The entry has a resolution of 4.8 angstroms, and for the protein it holds the alpha carbons only.

Run: python fetch.py 1LBG.pdb   writes extract/ and SHA256SUMS
     python fetch.py --check    checks the file of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract" / "trace.csv"
SUMS = HERE / "SHA256SUMS"
ROWS = 4 * 357 + 4 * 21


def main():
    if "--check" in sys.argv[1:]:
        data = OUT.read_bytes()
        good = SUMS.read_text(encoding="utf-8").split()[0] == hashlib.sha256(data).hexdigest() and data.count(b"\n") - 1 == ROWS
        print(f"The extract has its checksum and {ROWS} rows." if good else "The extract differs from the script.")
        return 0 if good else 1
    seen = {}
    for line in Path(sys.argv[1]).read_text(encoding="ascii").splitlines():
        if line.startswith("ENDMDL"):
            break
        if line.startswith("ATOM"):
            key = (line[21], int(line[22:26]), line[17:20].strip())
            seen.setdefault(key, {})[line[12:16].strip()] = [float(line[k:k + 8]) for k in (30, 38, 46)]
    rows = []
    for (chain, number, name), atoms in seen.items():
        if chain in "ABCD":
            rows.append([chain, number, name, *atoms["CA"], "", "", ""])
        else:
            rows.append([chain, number, name[-1], *atoms["C1'"], *atoms.get("P", ["", "", ""])])
    assert len(rows) == ROWS, len(rows)
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["chain", "number", "residue", "x", "y", "z", "px", "py", "pz"])
        w.writerows(rows)
    SUMS.write_text(f"{hashlib.sha256(OUT.read_bytes()).hexdigest()}  extract/trace.csv\n", encoding="utf-8")
    print(len(rows), "rows in extract/trace.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
