"""Write the extracts of the data set "ribonuclease-fold" of M1, Chapter 6, and check them.

The source is Protein Data Bank entry 7RSA [@wlodawer1988], ribonuclease A from the pancreas of cattle, 124 residues, by
X-ray diffraction at 0.126 nm. The file was downloaded from https://files.rcsb.org/download/7RSA.pdb on 2026-12-29.

extract/atoms.csv, one row for each heavy atom of the chain (without water, hydrogen and the solvent molecule):
  residue     number of the residue, 1 to 124
  letter      the amino acid in the one-letter code
  kind        H helix, E strand, C other, from the HELIX and SHEET records of the entry
  atom        name of the atom in the entry
  x_nm y_nm z_nm   place in nanometres, to 0.0001 nm. Where an atom has two places, the first one (A) is kept.

extract/exposure.csv, one row for each residue:
  residue, letter, kind   as above
  group       oily (A V L I M F W P C), polar (G S T Y N Q H) or charged (D E K R)
  area_nm2    area of the side chain that a ball of water, radius 0.14 nm, can touch in the whole molecule
  free_nm2    the same area when the residue is taken out of the molecule and stands by itself in the same pose
  exposed     area_nm2 / free_nm2, from 0 (buried) to 1

The areas are computed here by the method of Shrake and Rupley with 960 points on each atom and the radii C 0.170,
N 0.155, O 0.152, S 0.180 nm. For glycine, which has no side chain, the alpha carbon stands in. They are a calculation
from a measured structure.

Run: python fetch.py 7RSA.pdb   writes both extracts and SHA256SUMS from the file of the entry
     python fetch.py --check    checks the extracts against SHA256SUMS and counts the rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
FILES = {"atoms.csv": 951, "exposure.csv": 124}
ONE = dict(zip("ALA ARG ASN ASP CYS GLN GLU GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL".split(),
               "ARNDCQEGHILKMFPSTWYV", strict=True))
GROUP = {**dict.fromkeys("AVLIMFWPC", "oily"), **dict.fromkeys("GSTYNQH", "polar"), **dict.fromkeys("DEKR", "charged")}
RADIUS = {"C": 0.170, "N": 0.155, "O": 0.152, "S": 0.180}
PROBE, POINTS = 0.14, 960
MAIN = ("N", "CA", "C", "O", "OXT")


def read(path):
    atoms, kind = [], {}
    with open(path, encoding="ascii") as fh:
        for line in fh:
            if line.startswith("HELIX"):
                kind.update(dict.fromkeys(range(int(line[21:25]), int(line[33:37]) + 1), "H"))
            elif line.startswith("SHEET"):
                kind.update(dict.fromkeys(range(int(line[22:26]), int(line[33:37]) + 1), "E"))
            elif line.startswith("ATOM") and line[16] in " A" and line[76:78].strip() in RADIUS:
                atoms.append((int(line[22:26]), ONE[line[17:20]], line[12:16].strip(), line[76:78].strip(),
                              tuple(float(line[a:a + 8]) / 10 for a in (30, 38, 46))))
    return atoms, kind


def sphere(n):
    turn = math.pi * (3 - math.sqrt(5))
    out = []
    for i in range(n):
        y = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(1 - y * y)
        out.append((r * math.cos(turn * i), y, r * math.sin(turn * i)))
    return out


def area(atom, others, ball):
    """The area round one atom that the centre of a ball of water can reach."""
    r = RADIUS[atom[3]] + PROBE
    p = atom[4]
    near = []
    for o in others:
        if o is not atom:
            s = RADIUS[o[3]] + PROBE
            d2 = sum((a - b) ** 2 for a, b in zip(o[4], p, strict=True))
            if d2 < (r + s) ** 2:
                near.append((d2, o[4], s * s))
    near.sort()
    free = 0
    for u in ball:
        q = [a + r * b for a, b in zip(p, u, strict=True)]
        if all((q[0] - o[0]) ** 2 + (q[1] - o[1]) ** 2 + (q[2] - o[2]) ** 2 >= s2 for _, o, s2 in near):
            free += 1
    return 4 * math.pi * r * r * free / len(ball)


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build(path):
    atoms, kind = read(path)
    ball = sphere(POINTS)
    one = [[n, a, kind.get(n, "C"), name, *(f"{v:.4f}" for v in xyz)] for n, a, name, _, xyz in atoms]
    two = []
    for n in range(1, 125):
        own = [a for a in atoms if a[0] == n]
        side = [a for a in own if a[2] not in MAIN] or [a for a in own if a[2] == "CA"]
        inside = sum(area(a, atoms, ball) for a in side)
        free = sum(area(a, own, ball) for a in side)
        two.append([n, own[0][1], kind.get(n, "C"), GROUP[own[0][1]], f"{inside:.3f}", f"{free:.3f}",
                    f"{inside / free:.3f}"])
    return {"atoms.csv": table(["residue", "letter", "kind", "atom", "x_nm", "y_nm", "z_nm"], one),
            "exposure.csv": table(["residue", "letter", "kind", "group", "area_nm2", "free_nm2", "exposed"], two)}


def main():
    if "--check" in sys.argv[1:]:
        with open(SUMS, encoding="utf-8") as fh:
            sums = {line.split()[1]: line.split()[0] for line in fh}
        for name, rows in FILES.items():
            with open(os.path.join(HERE, "extract", name), "rb") as fh:
                data = fh.read()
            if hashlib.sha256(data).hexdigest() != sums[f"extract/{name}"] or data.count(b"\n") != rows + 1:
                print(f"extract/{name} differs from SHA256SUMS or has a wrong number of rows")
                return 1
        print("The extracts are as the script wrote them.")
        return 0
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    lines = []
    for name, data in build(sys.argv[1]).items():
        with open(os.path.join(HERE, "extract", name), "wb") as fh:
            fh.write(data)
        lines.append(f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n")
        print(name, data.count(b"\n") - 1, "rows")
    with open(SUMS, "w", encoding="utf-8") as fh:
        fh.writelines(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
