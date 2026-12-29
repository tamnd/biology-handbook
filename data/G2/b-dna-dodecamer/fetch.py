"""Write the extracts of the data set "A complete turn of the double helix" of G2, Chapter 2, and check them.

The input is one coordinate file of the Protein Data Bank (https://files.rcsb.org/download/1BNA.pdb), read on 2026-12-29:
the crystal structure of the DNA dodecamer CGCGAATTCGCG at 0.19 nm resolution [@drew1981]. Protein Data Bank files are free
of all copyright restrictions (CC0 1.0). The file stays out of git. Strand A has the numbers 1 to 12 and strand B the numbers
13 to 24, each from its 5' end. Base n of strand A is paired with base 25 - n of strand B.

extract/atoms.csv: one row for each atom of the two strands, without hydrogens and without water.
  strand      A or B
  number      the place of the nucleotide, 1 to 12 in strand A and 13 to 24 in strand B
  base        A, C, G or T
  atom        name of the atom in the entry; P is phosphorus, and a prime marks an atom of the sugar
  x_nm, y_nm, z_nm   the place of the atom, in nanometres. The axis of the helix is turned onto z, and the 5' end of strand
              A is at the high end. The turn is a pure rotation, so a right-handed helix stays right-handed.

extract/steps.csv: one row for each of the twelve base pairs, from the 5' end of strand A.
  pair        number of the pair, 1 to 12
  bases       the base of strand A, then the base of strand B
  width_nm    distance between the two C1' atoms, the carbons of the two sugars that hold the bases
  rise_nm     distance along the axis from this pair to the next (from the middles of the lines C1' to C1')
  turn_deg    angle about the axis from this pair to the next (of the lines C1' to C1')

extract/grooves.csv: one row for each pair of phosphorus atoms that face each other over a groove.
  groove      minor or major
  a, b        numbers of the nucleotides of strand A and strand B whose P atoms are used
  p_p_nm      distance between the two P atoms
  width_nm    the same less 0.58 nm, which is the room that the two phosphate groups take themselves

extract/helix.csv: the whole helix in four numbers.
  turn_deg    angle from one pair to the next, for the whole helix
  pairs_per_turn   360 degrees divided by that angle
  rise_nm     distance along the axis from one pair to the next, for the whole helix
  p_radius_nm mean distance of the phosphorus atoms from the axis

The axis comes from one screw motion: the turn and the shift that together carry the C1' and P atoms of pairs 1 to 11 as near as
possible onto the same atoms of pairs 2 to 12 (least squares). The axis of that motion is the axis of the helix.

Run: python fetch.py FILE           reads FILE (1BNA.pdb), writes extract/ and SHA256SUMS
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
FILES = ["atoms.csv", "grooves.csv", "helix.csv", "steps.csv"]
PHOSPHATES = 0.58


def read(path):
    """The atoms: (strand, number, base, atom) -> place in nanometres."""
    out = {}
    with open(path, encoding="ascii", errors="replace") as f:
        for line in f:
            base = line[17:20].strip()
            if line[:6] == "ATOM  " and base in ("DA", "DC", "DG", "DT") and line[76:78].strip() != "H":
                k = (line[21], int(line[22:26]), base[1], line[12:16].strip())
                out.setdefault(k, [float(line[a:a + 8]) / 10 for a in (30, 38, 46)])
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


def one(atoms, name):
    return {k[1]: p for k, p in atoms.items() if k[3] == name}


def screw(first, second):
    """The turn (as a matrix), its axis, its angle and its shift that carry the points of `first` onto those of `second`."""
    n = len(first)
    a = [sum(p[i] for p in first) / n for i in range(3)]
    b = [sum(p[i] for p in second) / n for i in range(3)]
    s = [[sum((p[i] - a[i]) * (q[j] - b[j]) for p, q in zip(first, second)) for j in range(3)] for i in range(3)]
    k = [[s[0][0] + s[1][1] + s[2][2], s[1][2] - s[2][1], s[2][0] - s[0][2], s[0][1] - s[1][0]],
         [s[1][2] - s[2][1], s[0][0] - s[1][1] - s[2][2], s[0][1] + s[1][0], s[2][0] + s[0][2]],
         [s[2][0] - s[0][2], s[0][1] + s[1][0], s[1][1] - s[0][0] - s[2][2], s[1][2] + s[2][1]],
         [s[0][1] - s[1][0], s[2][0] + s[0][2], s[1][2] + s[2][1], s[2][2] - s[0][0] - s[1][1]]]
    lift = sum(abs(x) for row in k for x in row)
    q = [1.0, 0.1, 0.2, 0.3]
    for _ in range(20000):
        q = [sum(k[i][j] * q[j] for j in range(4)) + lift * q[i] for i in range(4)]
        size = math.sqrt(sum(x * x for x in q))
        q = [x / size for x in q]
    if q[0] < 0:
        q = [-x for x in q]
    w = unit(q[1:])
    angle = 2 * math.atan2(math.sqrt(dot(q[1:], q[1:])), q[0])
    moved = [math.cos(angle) * a[i] + math.sin(angle) * cross(w, a)[i] + (1 - math.cos(angle)) * dot(w, a) * w[i]
             for i in range(3)]
    t = minus(b, moved)
    rise = dot(t, w)
    side = [t[i] - rise * w[i] for i in range(3)]
    turn = cross(w, side)
    middle = [side[i] / 2 + turn[i] / (2 * math.tan(angle / 2)) for i in range(3)]
    return w, angle, rise, middle


def turned(atoms):
    """The atoms with the helix axis on z and the 5' end of strand A on top, and the turn and the rise of the helix."""
    first, second = [], []
    for name in ("C1'", "P"):
        c = one(atoms, name)
        for n in range(1, 12):
            if all(k in c for k in (n, n + 1, 25 - n, 24 - n)):
                first += [c[n], c[25 - n]]
                second += [c[n + 1], c[24 - n]]
    w, angle, rise, middle = screw(first, second)
    c = one(atoms, "C1'")
    ez = w if dot(w, minus(c[1], c[12])) > 0 else [-x for x in w]
    ex = unit(cross([0.0, 1.0, 0.0], ez))
    ey = cross(ez, ex)
    flat = {k: [dot(minus(p, middle), e) for e in (ex, ey, ez)] for k, p in atoms.items()}
    mid = sum(q[2] for q in one(flat, "C1'").values()) / 24
    return {k: [x, y, z - mid] for k, (x, y, z) in flat.items()}, math.degrees(angle), abs(rise)


def table(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue().encode("utf-8")


def build(path):
    atoms, angle, rise = turned(read(path))
    base = {k[1]: k[2] for k in atoms}
    c, p = one(atoms, "C1'"), one(atoms, "P")
    steps = []
    for n in range(1, 13):
        a, b = c[n], c[25 - n]
        row = [n, base[n] + base[25 - n], f"{math.dist(a, b):.3f}", "", ""]
        if n < 12:
            a2, b2 = c[n + 1], c[24 - n]
            row[3] = f"{(a[2] + b[2] - a2[2] - b2[2]) / 2:.3f}"
            u, v = minus(b, a), minus(b2, a2)
            row[4] = f"{math.degrees(math.atan2(v[0] * u[1] - v[1] * u[0], u[0] * v[0] + u[1] * v[1])):.1f}"
        steps.append(row)
    grooves = []
    for groove, total in (("minor", 29), ("major", 22)):
        for a in sorted(k for k in p if k <= 12):
            b = total - a
            if b in p and b > 12:
                d = math.dist(p[a], p[b])
                grooves.append([groove, a, b, f"{d:.3f}", f"{d - PHOSPHATES:.3f}"])
    rows = [(*k, *(f"{x:.4f}" for x in q)) for k, q in sorted(atoms.items(), key=lambda t: t[0][1])]
    radius = sum(math.hypot(q[0], q[1]) for q in p.values()) / len(p)
    helix = [[f"{angle:.1f}", f"{360 / angle:.1f}", f"{rise:.3f}", f"{radius:.3f}"]]
    return {"atoms.csv": table(["strand", "number", "base", "atom", "x_nm", "y_nm", "z_nm"], rows),
            "helix.csv": table(["turn_deg", "pairs_per_turn", "rise_nm", "p_radius_nm"], helix),
            "steps.csv": table(["pair", "bases", "width_nm", "rise_nm", "turn_deg"], steps),
            "grooves.csv": table(["groove", "a", "b", "p_p_nm", "width_nm"], grooves)}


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
