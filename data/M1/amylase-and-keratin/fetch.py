"""Write the paths of two protein chains for the figures of M1, Chapter 1, and check them.

The first path is human salivary amylase, Protein Data Bank entry 1MFV [@ramasubbu2003], with the six rings of a molecule
that lies in its cleft as a piece of starch does and that the enzyme cannot cut. The second is a piece of the
keratin of human skin, two chains side by side, entry 3TNU [@lee2012keratin]. The coordinates are turned so that the
molecule lies well on a page. The cleft of amylase faces the reader and runs across the page;
keratin has its long axis across the page.

Columns:
  protein        amylase or keratin
  chain          the letter of the chain in the entry
  residue        the number of the residue in the entry
  kind           R for the middle of a ring of the bound molecule (chain R, numbered 1 to 6, the cut between 4 and 5);
                 H in an alpha helix, E in a strand of a sheet, C elsewhere, after the HELIX and SHEET lines of the entry
  x, y, z        the alpha carbon in units of 0.1 nm; x to the right, y up, z toward the reader
  ox, oy, oz     the direction from the carbon to the oxygen of the C=O group, length 1, and 0 for a ring

Run: python fetch.py <folder>   reads 1MFV.pdb and 3TNU.pdb in the folder (from https://files.rcsb.org/download/),
                                writes extract/paths.csv, then SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS and its number of rows, and writes nothing
The script needs only the Python standard library and no network.
"""

import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "paths.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")
HEAD = "protein,chain,residue,kind,x,y,z,ox,oy,oz"
ROWS = 496 + 6 + 90 + 95
# the rings in the order of the chain: four before the place of the cut and two after it
RINGS = (("A", 501), ("B", 2), ("B", 1), ("A", 504), ("C", 2), ("C", 1))
IN_RING = {"C1", "C2", "C3", "C4", "C5", "O5", "C7"}


def sub(a, b):
    return [p - q for p, q in zip(a, b)]


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def unit(a):
    n = math.sqrt(dot(a, a))
    return [p / n for p in a]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def mean(points):
    return [sum(p[k] for p in points) / len(points) for k in range(3)]


def frame(up, right):
    """The three rows right, up and toward the reader."""
    u = unit(up)
    r = unit([p - dot(right, u) * q for p, q in zip(right, u)])
    return [r, u, cross(r, u)]


def read(path):
    """The alpha carbon, the C and the O of each residue, and the letters H and E, and the atoms of the rings."""
    atoms, kind, ring = {}, {}, {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("HELIX"):
                kind.update({(line[19], n): "H" for n in range(int(line[21:25]), int(line[33:37]) + 1)})
            elif line.startswith("SHEET"):
                kind.update({(line[21], n): "E" for n in range(int(line[22:26]), int(line[33:37]) + 1)})
            elif line.startswith(("ATOM", "HETATM")) and line[16] in " A" and line[12:16].strip() in ("CA", "C", "O"):
                if line[17:20].strip() in ("CA", "HOH"):
                    continue
                xyz = [float(line[i:i + 8]) for i in (30, 38, 46)]
                atoms.setdefault((line[21], int(line[22:26])), {})[line[12:16].strip()] = xyz
            elif line.startswith("ENDMDL"):
                break
            elif line.startswith("HETATM") and line[17:20] in ("HMC", "GLC", "AGL") and line[12:16].strip() in IN_RING:
                ring.setdefault((line[21], int(line[22:26])), []).append([float(line[i:i + 8]) for i in (30, 38, 46)])
    return {k: v for k, v in atoms.items() if len(v) == 3}, kind, ring


def rows(folder):
    out = []
    for name, code in (("amylase", "1MFV"), ("keratin", "3TNU")):
        atoms, kind, ring = read(os.path.join(folder, code + ".pdb"))
        ca = {k: v["CA"] for k, v in atoms.items()}
        mid = mean(list(ca.values()))
        if name == "amylase":
            sugar = [mean(ring[k]) for k in RINGS]
            toward = sub(mean(sugar), mid)
            right = sub(sugar[-1], sugar[0])  # along the cleft
            t, r = frame(right, toward)[0], unit(right)
            view = [r, cross(t, r), t]
        else:
            a = mean([ca["A", n] for n in range(332, 340)])
            b = mean([ca["A", n] for n in range(412, 420)])
            other = sub(mean([ca["B", n] for n in range(425, 440)]), mean([ca["A", n] for n in range(374, 389)]))
            view = [unit(sub(b, a))]
            o = unit([p - dot(other, view[0]) * q for p, q in zip(other, view[0])])
            view += [o, cross(view[0], o)]
        turned = {k: [dot(r, sub(p, mid)) for r in view] for k, p in ca.items()}
        half = [(max(p[k] for p in turned.values()) + min(p[k] for p in turned.values())) / 2 for k in range(3)]
        for (chain, n), p in sorted(turned.items()):
            way = unit(sub(atoms[chain, n]["O"], atoms[chain, n]["C"]))
            o = [dot(r, way) for r in view]
            x = [q - h for q, h in zip(p, half)]
            out.append([name, chain, str(n), kind.get((chain, n), "C"), *(f"{q + 0.0:.1f}" for q in x), *(f"{q + 0.0:.2f}" for q in o)])
        for k, p in enumerate(sugar if name == "amylase" else [], 1):
            x = [dot(r, sub(p, mid)) - h for r, h in zip(view, half)]
            out.append([name, "R", str(k), "R", *(f"{q + 0.0:.1f}" for q in x), "0", "0", "0"])
    return out


def main():
    args = sys.argv[1:]
    if args == ["--check"]:
        with open(OUT, "rb") as f:
            data = f.read()
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == f"{hashlib.sha256(data).hexdigest()}  extract/paths.csv\n"
        same = same and data.decode().count("\n") == ROWS + 1
        print("The extract is as the script writes it." if same else "The extract differs from the script.")
        return 0 if same else 1
    if len(args) != 1:
        print(__doc__)
        return 2
    table = rows(args[0])
    data = ("\n".join([HEAD, *(",".join(r) for r in table)]) + "\n").encode()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/paths.csv\n")
    print(f"{len(table)} rows in extract/paths.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
