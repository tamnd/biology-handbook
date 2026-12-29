"""Write the extract of the enzyme EcoRI on DNA (G2, Chapter 13), and check it.

The rows are coordinates of entry 1CKQ of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0) [@pdb1ckq].
The file of the biological unit was downloaded from https://files.rcsb.org/download/1CKQ-assembly1.cif.gz on 2026-12-29. The crystal holds
one chain of the enzyme and one strand of DNA for each unit; the file of the biological unit adds the partners with the two-fold axis.

extract/trace.csv, one row for each residue
  chain      A and B are the two protein chains; C and D are the two strands of the DNA, TCGCGAATTCGCG each
  number     residue number (protein: as in the entry; DNA: 1 to 13 from the 5' end)
  residue    three-letter name of the amino acid, or the base A, C, G, T
  x, y, z    position in angstroms of the alpha carbon (protein) or of C1' (DNA)
  px, py, pz position in angstroms of the phosphorus (DNA; empty for protein and for the first nucleotide of a strand)

The enzyme cuts between nucleotides 5 (G) and 6 (A) of each strand, beside the phosphorus of nucleotide 6.

Run: python fetch.py 1CKQ-assembly1.cif   writes extract/ and SHA256SUMS
     python fetch.py --check              checks the file of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract" / "trace.csv"
SUMS = HERE / "SHA256SUMS"
CHAIN = {"B": "A", "B-2": "B", "A": "C", "A-2": "D"}      # name in the file: name here
ROWS = 2 * 261 + 2 * 13


def main():
    if "--check" in sys.argv[1:]:
        data = OUT.read_bytes()
        good = SUMS.read_text(encoding="utf-8").split()[0] == hashlib.sha256(data).hexdigest() and data.count(b"\n") - 1 == ROWS
        print(f"The extract has its checksum and {ROWS} rows." if good else "The extract differs from the script.")
        return 0 if good else 1
    seen, names = {}, []
    for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
        if line.startswith("_atom_site."):
            names.append(line.strip().split(".")[1])
        if line.startswith("ATOM"):
            r = dict(zip(names, line.split()))
            if r["label_asym_id"] in CHAIN and r["label_alt_id"] in ".A":
                chain = CHAIN[r["label_asym_id"]]
                number = int(r["label_seq_id"] if chain in "CD" else r["auth_seq_id"])
                seen.setdefault((chain, number, r["label_comp_id"]), {})[r["label_atom_id"].strip('"')] = [float(r["Cartn_" + k]) for k in "xyz"]
    rows = []
    for (chain, number, name), atoms in sorted(seen.items(), key=lambda t: t[0][:2]):
        if chain in "AB":
            rows.append([chain, number, name, *atoms["CA"], "", "", ""])
        else:
            rows.append([chain, number, name[-1], *atoms["C1'"], *atoms.get("P", ["", "", ""])])
    for k in "CD":
        assert "".join(r[2] for r in rows if r[0] == k) == "TCGCGAATTCGCG"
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
