"""Write the extract of the data set "A pair of keratin helices" of M1, Chapter 7, and check it.

The input is one coordinate file of the Protein Data Bank (https://files.rcsb.org/download/3TNU.pdb), read on 2026-12-29:
the crystal structure of a piece of human keratin 14 with a piece of human keratin 5 [@lee2012a]. Protein Data Bank files
are free of all copyright restrictions (CC0 1.0). The file stays out of git.

extract/backbone.csv: three rows for each residue of the two chains that the crystal shows.
  chain       A is keratin 14, B is keratin 5
  number      the number of the residue in the entry, which is its place in the whole keratin
  residue     three-letter code of the amino acid
  atom        CA, C or O
  x_nm, y_nm, z_nm   the place of the atom, in nanometres. The axis of the pair is turned onto z, and the N ends are at the low
              end. The turn is a pure rotation, so left stays left and right stays right.

An atom with two positions in the file counts with the first position.

Run: python fetch.py FILE           reads FILE (3TNU.pdb), writes extract/ and SHA256SUMS
     python fetch.py --check        checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["backbone.csv"]
ATOMS = ["CA", "C", "O"]


def read(path):
    """The atoms: (chain, number, residue, atom) -> place in angstroms."""
    out = {}
    with open(path, encoding="ascii", errors="replace") as f:
        for line in f:
            if line[:6] != "ATOM  " or line[21] not in "AB" or line[12:16].strip() not in ATOMS:
                continue
            k = (line[21], int(line[22:26]), line[17:20].strip(), line[12:16].strip())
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
    """The atoms with the axis of the pair on z: from the mean of the first 14 alpha carbons of the two chains to the mean of
    the last 14."""
    ends = {c: sorted(k[1] for k in atoms if k[0] == c and k[3] == "CA") for c in "AB"}
    ca = {k: p for k, p in atoms.items() if k[3] == "CA"}
    low = mean([p for k, p in ca.items() if k[1] in ends[k[0]][:14]])
    high = mean([p for k, p in ca.items() if k[1] in ends[k[0]][-14:]])
    ez = unit(minus(high, low))
    ex = unit(cross([0.0, 1.0, 0.0], ez))
    ey = cross(ez, ex)
    mid = mean(list(ca.values()))
    return {k: [dot(minus(p, mid), e) for e in (ex, ey, ez)] for k, p in atoms.items()}


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build(path):
    atoms = turned(read(path))
    rows = [(*k, *(f"{x / 10:.4f}" for x in p)) for k, p in sorted(atoms.items(), key=lambda t: (t[0][0], t[0][1], ATOMS.index(t[0][3])))]
    return {"backbone.csv": table(["chain", "number", "residue", "atom", "x_nm", "y_nm", "z_nm"], rows)}


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if sys.argv[1:] == ["--check"]:
        with open(sums, encoding="ascii") as f:
            for line in f:
                want, name = line.split()
                with open(os.path.join(HERE, name), "rb") as g:
                    if hashlib.sha256(g.read()).hexdigest() != want:
                        sys.exit(f"{name}: changed")
        print("the extract agrees with SHA256SUMS")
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
