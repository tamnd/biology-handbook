"""Write the extract of the two haemoglobin structures of A2, Chapter 12, and check it.

The rows are coordinates of two entries of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0).
The coordinate files were downloaded from https://files.rcsb.org/download/ on 2026-12-29.

  2HHB  human haemoglobin without oxygen, chains A, B, C, D [@fermi1984]
  1HHO  human haemoglobin with oxygen, the biological assembly (1HHO.pdb1) [@shaanan1983]

The entry 1HHO holds one alpha and one beta chain. The assembly file holds this pair twice, in two models.
The chains of the second model are called C and D here, so that A, B, C, D mean the same in both entries.
Chains A and C are alpha, chains B and D are beta, and B sits beside A in the firm pair.

extract/backbone.csv     one row for each residue
  structure, chain, number, residue   PDB code, chain letter, residue number and three-letter name
  kind                                H helix, C other, from the HELIX records of 2HHB for both entries
  x, y, z                             position of the alpha carbon in angstroms
  ox, oy, oz                          position of the oxygen of the peptide group in angstroms
extract/atoms.csv        the haem groups, one row for each atom

Run: python fetch.py FOLDER    reads 2HHB.pdb and 1HHO.pdb1 from FOLDER, writes extract/ and SHA256SUMS
     python fetch.py --check   checks the files of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {"2HHB": "2HHB.pdb", "1HHO": "1HHO.pdb1"}
SECOND = {"A": "C", "B": "D"}
ROWS = {"backbone.csv": 4 * (141 + 146), "atoms.csv": 8 * 43}


def read(folder, code):
    """Residues by chain, haem atoms and helices of an entry."""
    res, het, spans, model = {}, [], [], 1
    with open(os.path.join(folder, FILES[code]), encoding="ascii") as f:
        for l in f:
            if l.startswith("MODEL "):
                model = int(l.split()[1])
            elif l.startswith("HELIX "):
                spans.append((l[19], int(l[21:25]), int(l[33:37])))
            elif l[:6] in ("ATOM  ", "HETATM") and l[16] in " A":
                name, rn, ch, n = l[12:16].strip(), l[17:20].strip(), l[21], int(l[22:26])
                if model == 2:
                    ch = SECOND[ch]
                p = [float(l[30:38]), float(l[38:46]), float(l[46:54])]
                if l.startswith("ATOM"):
                    res.setdefault(ch, {}).setdefault(n, (rn, {}))[1][name] = p
                elif rn == "HEM":
                    el = (l[76:78].strip() or ("Fe" if name == "FE" else name[0])).capitalize()
                    het.append((ch, rn, name, el, p))
    return res, het, spans


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = True
        for line in open(sums, encoding="utf-8"):
            digest, name = line.split()
            data = open(os.path.join(HERE, name), "rb").read()
            count = data.count(b"\n") - 1
            good = good and hashlib.sha256(data).hexdigest() == digest and count == ROWS[os.path.basename(name)]
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    folder = sys.argv[1]
    got = {code: read(folder, code) for code in FILES}
    spans = got["2HHB"][2]
    back, atoms = [], []
    for code in FILES:
        res, het, _ = got[code]
        for ch in "ABCD":
            for n in sorted(res[ch]):
                name, at = res[ch][n]
                kind = "H" if any(c == ch and i <= n <= j for c, i, j in spans) else "C"
                back.append([code, ch, n, name, kind, *at["CA"], *at.get("O", at["C"])])
            atoms += [[code, ch, rn, k, e, *p] for c, rn, k, e, p in het if c == ch]

    files = {
        "backbone.csv": (["structure", "chain", "number", "residue", "kind", "x", "y", "z", "ox", "oy", "oz"], back),
        "atoms.csv": (["structure", "chain", "group", "atom", "element", "x", "y", "z"], atoms),
    }
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    lines = []
    for name, (head, rows) in files.items():
        path = os.path.join(HERE, "extract", name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        lines.append(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/{name}\n")
        print(len(rows), "rows in extract/" + name)
    with open(sums, "w", encoding="utf-8") as f:
        f.writelines(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
