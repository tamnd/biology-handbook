"""Write the extract of the two structures of M2, Chapter 6, and check it.

The rows are coordinates of two entries of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0).
The coordinate files were downloaded from https://files.rcsb.org/download/<code>.pdb on 2026-12-29.

  5CSC  citrate synthase of chicken heart, open form, chains A and B [@liao1991]
  5CTS  the same enzyme, closed form, with oxaloacetate and carboxymethyl-CoA, chain A [@karpusas1990]

extract/backbone.csv     one row for each residue that the entry has
  structure, chain, number, residue   PDB code, chain letter, residue number and three-letter name
  kind                                H helix, E strand, C other, from the HELIX and SHEET records of the entry
  domain                              small for residues 275 to 380, large for all others
  x, y, z                             position of the alpha carbon in angstroms
  ox, oy, oz                          position of the oxygen of the peptide group in angstroms
extract/atoms.csv        oxaloacetate (OAA) and carboxymethyl-CoA (CMC) of 5CTS, one row for each atom that is not hydrogen

The second chain of 5CTS comes from the first by the turn of the crystal, (x, y, z) to (-x, y, -z), as the record BIOMT of the
entry says. The rows of 5CSC were turned and shifted as one body so that the large domain of its chain A lies on the large
domain of 5CTS with the least squared distance. The rows of 5CTS are as deposited.

Run: python fetch.py FOLDER    reads 5CSC.pdb and 5CTS.pdb from FOLDER, writes extract/ and SHA256SUMS (needs numpy)
     python fetch.py --check   checks the files of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SMALL = range(275, 381)
ROWS = {"backbone.csv": 1287, "atoms.csv": 61}


def read(folder, code):
    """Residues by chain, the small molecules, and the helices and strands."""
    res, het, spans = {}, [], []
    with open(os.path.join(folder, code + ".pdb"), encoding="ascii") as f:
        for l in f:
            if l.startswith("HELIX "):
                spans.append(("H", l[19], int(l[21:25]), int(l[33:37])))
            elif l.startswith("SHEET "):
                spans.append(("E", l[21], int(l[22:26]), int(l[33:37])))
            elif l[:6] in ("ATOM  ", "HETATM") and l[16] in " A":
                name, rn, ch, n = l[12:16].strip(), l[17:20].strip(), l[21], int(l[22:26])
                p = [float(l[30:38]), float(l[38:46]), float(l[46:54])]
                if l.startswith("ATOM"):
                    res.setdefault(ch, {}).setdefault(n, (rn, {}))[1][name] = p
                elif rn in ("OAA", "CMC"):
                    het.append((ch, rn, name, l[76:78].strip() or name[0], p))
    return res, het, spans


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = True
        for line in open(sums, encoding="utf-8"):
            digest, name = line.split()
            data = open(os.path.join(HERE, name), "rb").read()
            good = good and hashlib.sha256(data).hexdigest() == digest and data.count(b"\n") - 1 == ROWS[os.path.basename(name)]
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    import numpy as np

    folder = sys.argv[1]
    got = {code: read(folder, code) for code in ("5CSC", "5CTS")}
    one, two = got["5CSC"][0]["A"], got["5CTS"][0]["A"]
    both = [n for n in sorted(one) if n in two and n not in SMALL and "CA" in one[n][1] and "CA" in two[n][1]]
    a, b = (np.array([r[n][1]["CA"] for n in both]) for r in (one, two))
    ma, mb = a.mean(0), b.mean(0)
    u, _, vt = np.linalg.svd((a - ma).T @ (b - mb))
    turn = (u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt).T

    def place(code, p):
        return [round(float(v), 3) for v in (turn @ (np.array(p) - ma) + mb if code == "5CSC" else p)]

    back, atoms = [], []
    for code, (res, het, spans) in got.items():
        for ch in sorted(res):
            for n in sorted(res[ch]):
                name, at = res[ch][n]
                if "CA" not in at:
                    continue
                kind = "C"
                for k, c, i, j in spans:
                    if c in (ch, " ") and i <= n <= j:
                        kind = k
                where = "small" if n in SMALL else "large"
                back.append([code, ch, n, name, kind, where, *place(code, at["CA"]), *place(code, at.get("O", at.get("C", at["CA"])))])
        atoms += [[code, ch, rn, k, e, *p] for ch, rn, k, e, p in het]
    files = {
        "backbone.csv": (["structure", "chain", "number", "residue", "kind", "domain", "x", "y", "z", "ox", "oy", "oz"], back),
        "atoms.csv": (["structure", "chain", "group", "atom", "element", "x", "y", "z"], atoms),
    }
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    out = []
    for name, (head, rows) in files.items():
        path = os.path.join(HERE, "extract", name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        out.append(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/{name}\n")
        print(len(rows), "rows in extract/" + name)
    with open(sums, "w", encoding="utf-8") as f:
        f.writelines(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
