"""Write the extracts of the data set "Backbone geometry of eleven proteins" of M1, Chapter 4, and check them.

The input is eleven coordinate files of the Protein Data Bank (https://files.rcsb.org/download/<entry>.pdb), read on
2026-12-29. Protein Data Bank files are free of all copyright restrictions (CC0 1.0). The files stay out of git. This script
computes the numbers below from the atom positions of the first chain of each file.

extract/angles.csv: one row for each residue of ten proteins that are known at a resolution of 0.100 nm or better.
  entry       code of the entry in the Protein Data Bank
  number      number of the residue in the entry
  residue     three-letter code of the amino acid
  phi, psi    the two turning angles of the backbone at this residue, in degrees, from -180 to 180
  omega       the angle across the peptide bond before this residue, in degrees; near 180 is trans, near 0 is cis
  c_n_nm      length of the peptide bond C-N before this residue, in nanometres
  kind        helix, strand or other, from the pattern of the backbone hydrogen bonds (see below)
  turn        yes when this residue is the second of a beta turn: the alpha carbons of the residue before it and of the second
              residue after it are less than 0.700 nm apart, and neither central residue is in a helix
  turn_bond   yes when such a turn has the hydrogen bond from the NH of its fourth residue to the CO of its first

extract/gb1.csv: the atoms N, CA, C, O and CB of the B1 domain of protein G, entry 2QMT, in nanometres, with the kind.

A backbone hydrogen bond has an energy below -0.5 kcal/mol (-2.1 kJ/mol) in the electric model of Kabsch and Sander
[@kabsch1983]: E = 27.9 (1/r(ON) + 1/r(CH) - 1/r(OH) - 1/r(CN)) kcal/mol with the distances in angstroms. A helix has two or more
bonds in a row from residue n + 4 to residue n. A strand has a residue in a bridge, which is two bonds of the ladder pattern of a
sheet. The rules here are shorter than those of the program DSSP, so a few residues at the ends of a helix or a strand can differ.

An atom with two positions in the file counts with the first position. A residue is left out when the B value of N, CA or C is 30 or
more, because the position of such an atom is not sharp.

Run: python fetch.py FOLDER         reads FOLDER/<entry>.pdb, downloads a file that is not there, writes extract/ and SHA256SUMS
     python fetch.py --check        checks the extracts against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
TEN = ["3NIR", "2VB1", "1US0", "1GCI", "1PQ7", "1N55", "1X8Q", "1MUW", "1NLS", "1A6M"]
ONE = "2QMT"
FILES = ["angles.csv", "gb1.csv"]
NAMES = {"H": "helix", "E": "strand", "-": "other"}


def vec(a, b):
    return [b[i] - a[i] for i in range(3)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def dist(a, b):
    return math.sqrt(dot(vec(a, b), vec(a, b)))


def dihedral(p0, p1, p2, p3):
    """The turning angle about the line p1-p2, in degrees: 0 when p0 and p3 are on the same side."""
    b0, b1, b2 = vec(p1, p0), vec(p1, p2), vec(p2, p3)
    size = math.sqrt(dot(b1, b1))
    u = [x / size for x in b1]
    v = [b0[i] - dot(b0, u) * u[i] for i in range(3)]
    w = [b2[i] - dot(b2, u) * u[i] for i in range(3)]
    return math.degrees(math.atan2(dot(cross(u, v), w), dot(v, w)))


def read(path):
    """The residues of the first chain, each a dictionary with its number, its name, its atoms and their B values."""
    found, chain = {}, None
    with open(path, encoding="ascii", errors="replace") as f:
        for line in f:
            if line.startswith("ENDMDL"):
                break
            if line[:6] not in ("ATOM  ", "HETATM"):
                continue
            chain = chain or line[21]
            if line[21] != chain or line[17:20] == "HOH":
                continue
            r = found.setdefault(line[22:27], {"number": int(line[22:26]), "name": line[17:20].strip(), "at": {}, "b": {}})
            atom = line[12:16].strip()
            if atom not in r["at"]:
                r["at"][atom] = [float(line[30:38]), float(line[38:46]), float(line[46:54])]
                r["b"][atom] = float(line[60:66])
    return [r for r in found.values() if all(a in r["at"] for a in ("N", "CA", "C", "O"))]


def geometry(res):
    """Angles, hydrogen bonds and kinds of a chain."""
    n = len(res)
    at = [r["at"] for r in res]
    link = [i > 0 and dist(at[i - 1]["C"], at[i]["N"]) < 1.6 for i in range(n)] + [False]
    bonds = set()
    for i in range(n):
        if not link[i] or res[i]["name"] == "PRO":
            continue
        c, o = at[i - 1]["C"], at[i - 1]["O"]
        size = dist(c, o)
        h = [at[i]["N"][k] + (c[k] - o[k]) / size for k in range(3)]
        for j in range(n):
            if abs(i - j) < 2 or dist(at[i]["CA"], at[j]["CA"]) > 9:
                continue
            e = 27.9 * (1 / dist(at[j]["O"], at[i]["N"]) + 1 / dist(at[j]["C"], h)
                        - 1 / dist(at[j]["O"], h) - 1 / dist(at[j]["C"], at[i]["N"]))
            if e < -0.5:
                bonds.add((i, j))
    kind = ["-"] * n
    for i in range(1, n - 4):
        if (i + 4, i) in bonds and (i + 3, i - 1) in bonds:
            kind[i:i + 4] = "HHHH"
    for i in range(1, n - 1):
        for j in range(i + 3, n - 1):
            parallel = {(i, j - 1), (j + 1, i)} <= bonds or {(j, i - 1), (i + 1, j)} <= bonds
            anti = {(i, j), (j, i)} <= bonds or {(i + 1, j - 1), (j + 1, i - 1)} <= bonds
            if parallel or anti:
                for k in (i, j):
                    if kind[k] != "H":
                        kind[k] = "E"
    out = []
    for i in range(n):
        phi = dihedral(at[i - 1]["C"], at[i]["N"], at[i]["CA"], at[i]["C"]) if link[i] else None
        omega = dihedral(at[i - 1]["CA"], at[i - 1]["C"], at[i]["N"], at[i]["CA"]) if link[i] else None
        psi = dihedral(at[i]["N"], at[i]["CA"], at[i]["C"], at[i + 1]["N"]) if link[i + 1] else None
        length = dist(at[i - 1]["C"], at[i]["N"]) if link[i] else None
        turn = (link[i] and i + 2 < n and link[i + 1] and link[i + 2] and "H" not in kind[i:i + 2]
                and dist(at[i - 1]["CA"], at[i + 2]["CA"]) < 7)
        out.append((phi, psi, omega, length, NAMES[kind[i]], turn, turn and (i + 2, i - 1) in bonds))
    return out


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def angle(x):
    return "" if x is None else f"{x:.1f}"


def build(folder):
    rows = []
    for entry in TEN:
        res = read(os.path.join(folder, entry + ".pdb"))
        for r, (phi, psi, omega, length, kind, turn, bond) in zip(res, geometry(res)):
            if max(r["b"][a] for a in ("N", "CA", "C")) >= 30:
                continue
            rows.append([entry, r["number"], r["name"], angle(phi), angle(psi), angle(omega),
                         "" if length is None else f"{length / 10:.4f}", kind, "yes" if turn else "no", "yes" if bond else "no"])
    yield table(["entry", "number", "residue", "phi", "psi", "omega", "c_n_nm", "kind", "turn", "turn_bond"], rows)
    res = read(os.path.join(folder, ONE + ".pdb"))
    rows = []
    for r, g in zip(res, geometry(res)):
        for atom in ("N", "CA", "C", "O", "CB"):
            if atom in r["at"]:
                rows.append([r["number"], r["name"], atom] + [f"{x / 10:.4f}" for x in r["at"][atom]] + [g[4]])
    yield table(["number", "residue", "atom", "x_nm", "y_nm", "z_nm", "kind"], rows)


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if sys.argv[1:] == ["--check"]:
        with open(sums, encoding="utf-8") as f:
            want = f.read()
        have = ""
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "rb") as f:
                have += f"{hashlib.sha256(f.read()).hexdigest()}  extract/{name}\n"
        print("The extracts match SHA256SUMS." if have == want else "The extracts differ from SHA256SUMS.")
        return 0 if have == want else 1
    if len(sys.argv) != 2:
        print("Run: python fetch.py FOLDER, or python fetch.py --check")
        return 2
    folder = sys.argv[1]
    os.makedirs(folder, exist_ok=True)
    for entry in TEN + [ONE]:
        path = os.path.join(folder, entry + ".pdb")
        if not os.path.exists(path):
            urllib.request.urlretrieve(f"https://files.rcsb.org/download/{entry}.pdb", path)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    lines = ""
    for name, data in zip(FILES, build(folder)):
        with open(os.path.join(HERE, "extract", name), "wb") as f:
            f.write(data)
        lines += f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n"
        print(name, data.count(b"\n") - 1, "rows")
    with open(sums, "w", encoding="utf-8") as f:
        f.write(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
