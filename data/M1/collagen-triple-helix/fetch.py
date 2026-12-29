"""Write the extracts of the data set "A collagen triple helix" of M1, Chapter 7, and check them.

The input is one coordinate file of the Protein Data Bank (https://files.rcsb.org/download/1CAG.pdb), read on 2026-12-29:
the crystal structure of a peptide of collagen form at 0.185 nm resolution [@bella1994]. Protein Data Bank files are free of all
copyright restrictions (CC0 1.0). The file stays out of git. The peptide has three equal chains of 30 residues. Each chain is
ten times Pro-Hyp-Gly, with one change: in the middle triplet the glycine is an alanine.

extract/atoms.csv: one row for each atom of the three chains, without hydrogens and without water.
  chain       A, B or C
  number      the place of the residue in its chain, from 1 to 30
  residue     three-letter code of the amino acid; HYP is hydroxyproline
  atom        name of the atom in the entry; OD1 is the oxygen of the hydroxyl group of hydroxyproline
  x_nm, y_nm, z_nm   the place of the atom, in nanometres. The axis of the triple helix is turned onto z, and the N ends are at the
              low end. The turn is a pure rotation, so left stays left and right stays right.

extract/bonds.csv: one row for each glycine or alanine at a third place of a chain that has a neighbour chain beside its NH.
  chain, number, residue   the residue that gives the NH
  to_chain, to_number, to_residue   the residue of another chain whose C=O oxygen is nearest to the N
  n_o_nm      the distance from N to O, in nanometres
  bond        yes when the distance is below 0.35 nm

An atom with two positions in the file counts with the first position.

Run: python fetch.py FILE           reads FILE (1CAG.pdb), writes extract/ and SHA256SUMS
     python fetch.py --check        checks the extracts against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["atoms.csv", "bonds.csv"]
FIRST = {"A": 0, "B": 30, "C": 60}


def read(path):
    """The atoms: (chain, number, residue, atom) -> place in angstroms."""
    out = {}
    with open(path, encoding="ascii", errors="replace") as f:
        for line in f:
            if line[:6] not in ("ATOM  ", "HETATM") or line[17:20] == "HOH" or line[21] not in FIRST:
                continue
            name = line[17:20].strip()
            if name not in ("PRO", "HYP", "GLY", "ALA"):
                continue
            atom = line[12:16].strip()
            if atom.startswith(("H", "D")):
                continue
            k = (line[21], int(line[22:26]) - FIRST[line[21]], name, atom)
            out.setdefault(k, [float(line[30:38]), float(line[38:46]), float(line[46:54])])
    return out


def minus(a, b):
    return [x - y for x, y in zip(a, b)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def unit(a):
    s = math.sqrt(dot(a, a))
    return [x / s for x in a]


def mean(points):
    return [sum(p[i] for p in points) / len(points) for i in range(3)]


def turned(atoms):
    """The atoms with the helix axis on z. The axis runs from the mean of the alpha carbons of the first six residues of
    the three chains to the mean of those of the last six."""
    low = mean([p for k, p in atoms.items() if k[3] == "CA" and k[1] <= 6])
    high = mean([p for k, p in atoms.items() if k[3] == "CA" and k[1] >= 25])
    ez = unit(minus(high, low))
    ex = unit(cross([0.0, 1.0, 0.0], ez))
    ey = cross(ez, ex)
    mid = mean([p for k, p in atoms.items() if k[3] == "CA"])
    return {k: [dot(minus(p, mid), e) for e in (ex, ey, ez)] for k, p in atoms.items()}


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build(path):
    atoms = turned(read(path))
    rows = [(*k, *(f"{x / 10:.4f}" for x in p)) for k, p in sorted(atoms.items(), key=lambda t: (t[0][0], t[0][1]))]
    oxygens = {k: p for k, p in atoms.items() if k[3] == "O"}
    bonds = []
    for (chain, n, name, atom), p in sorted(atoms.items()):
        if atom != "N" or n % 3:
            continue
        d, k = min((math.dist(p, q), k) for k, q in oxygens.items() if k[0] != chain)
        if d < 5:
            bonds.append((chain, n, name, *k[:3], f"{d / 10:.3f}", "yes" if d < 3.5 else "no"))
    return {"atoms.csv": table(["chain", "number", "residue", "atom", "x_nm", "y_nm", "z_nm"], rows),
            "bonds.csv": table(["chain", "number", "residue", "to_chain", "to_number", "to_residue", "n_o_nm", "bond"], bonds)}


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if sys.argv[1:] == ["--check"]:
        with open(sums, encoding="ascii") as f:
            for line in f:
                want, name = line.split()
                with open(os.path.join(HERE, name), "rb") as g:
                    if hashlib.sha256(g.read()).hexdigest() != want:
                        sys.exit(f"{name}: changed")
        print("all extracts agree with SHA256SUMS")
        return
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    done = build(sys.argv[1])
    with open(sums, "w", encoding="ascii") as f:
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "wb") as g:
                g.write(done[name])
            f.write(f"{hashlib.sha256(done[name]).hexdigest()}  extract/{name}\n")


if __name__ == "__main__":
    main()
