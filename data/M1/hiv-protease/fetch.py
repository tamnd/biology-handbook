"""Write the extract of HIV protease with indinavir for the drawings of M1, Chapter 14, and check it.

The rows are places of atoms in one crystal, read from entry 1HSG of the Protein Data Bank (https://www.rcsb.org), whose data
are in the public domain (CC0). The coordinate file was downloaded from https://files.rcsb.org/download/1HSG.pdb on
2026-12-29. The places are in angstroms, as in the file; 10 angstroms are 1 nanometre.

  1HSG  the protease of HIV-1 with indinavir in its tunnel, at 2.0 angstroms [@chen1994]

The title of the entry says "HIV II", but its two chains are the protease of HIV-1 (UniProt P03367).

atoms.csv, the medicine and what touches its middle:
  entry      entry of the Protein Data Bank
  chain      chain letter in the entry: A and B are the two halves of the enzyme
  number     number of the residue in the entry
  residue    three-letter name of the residue, MK1 for indinavir, HOH for water
  atom       name of the atom: N, CA, C and O are the backbone; the hydroxyl oxygen in the middle of indinavir is O2
  x, y, z    place in angstroms

chains.csv, the course of the two chains:
  entry, chain, number   as above
  kind       H in an alpha helix, E in a strand, C elsewhere, from the HELIX and SHEET lines of the file
  x, y, z    place of the alpha carbon in angstroms
  u, v, w    direction from the backbone carbon to its oxygen, of length 1

Run: python fetch.py FOLDER    reads FOLDER/pdb1hsg/1HSG.pdb and writes the extract, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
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
FILES = ("atoms.csv", "chains.csv")
SITE = (25, 50)  # the aspartate of the active site and the isoleucine at the tip of a flap, in each chain


def read(folder):
    """The atoms of the entry, and its helices and strands."""
    atoms, parts = {}, []
    with open(os.path.join(folder, "pdb1hsg", "1HSG.pdb"), encoding="ascii") as f:
        for line in f:
            if line.startswith("HELIX"):
                parts.append(("H", line[19], int(line[21:25]), int(line[33:37])))
            elif line.startswith("SHEET"):
                parts.append(("E", line[21], int(line[22:26]), int(line[33:37])))
            elif line[:6] in ("ATOM  ", "HETATM") and line[16] in " A" and line[76:78].strip() != "H":
                key = (line[21], int(line[22:26]), line[12:16].strip())
                xyz = tuple(float(line[i : i + 8]) for i in (30, 38, 46))
                atoms.setdefault(key, (line[17:20].strip(), xyz))
    return atoms, parts


def build(folder):
    atoms, parts = read(folder)
    drug = [xyz for residue, xyz in atoms.values() if residue == "MK1"]
    tips = [atoms[ch, 50, "N"][1] for ch in "AB"]
    sites, chains = [], []
    for (chain, number, atom), (residue, xyz) in atoms.items():
        water = residue == "HOH" and all(math.dist(xyz, t) < 3.5 for t in tips) and min(math.dist(xyz, d) for d in drug) < 3.5
        if residue == "MK1" or water or (chain in "AB" and number in SITE and residue in ("ASP", "ILE")):
            sites.append(["1HSG", chain, number, residue, atom, *(f"{v:.3f}" for v in xyz)])
    for chain in "AB":
        for number in range(1, 100):
            ca, c, o = (atoms[chain, number, a][1] for a in ("CA", "C", "O"))
            kind = next((k for k, ch, a, b in parts if ch == chain and a <= number <= b), "C")
            way = [f"{(q - p) / math.dist(c, o):.3f}" for p, q in zip(c, o)]
            chains.append(["1HSG", chain, number, kind, *(f"{v:.3f}" for v in ca), *way])
    return {
        "atoms.csv": text(["entry", "chain", "number", "residue", "atom", "x", "y", "z"], sites),
        "chains.csv": text(["entry", "chain", "number", "kind", "x", "y", "z", "u", "v", "w"], chains),
    }


def text(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue()


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--check":
        lines = []
        for name in FILES:
            with open(os.path.join(HERE, "extract", name), "rb") as f:
                lines.append(f"{hashlib.sha256(f.read()).hexdigest()}  extract/{name}\n")
        with open(SUMS, encoding="utf-8") as f:
            same = f.read() == "".join(lines)
        print("The extract is as the checksums say." if same else "The extract differs from the checksums.")
        return 0 if same else 1
    files = build(sys.argv[1])
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(SUMS, "w", encoding="utf-8") as sums:
        for name in FILES:
            data = files[name].encode("utf-8")
            with open(os.path.join(HERE, "extract", name), "wb") as f:
                f.write(data)
            sums.write(f"{hashlib.sha256(data).hexdigest()}  extract/{name}\n")
            print(f"{data.count(10) - 1} rows in extract/{name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
