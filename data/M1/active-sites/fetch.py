"""Write the extract of the data lab "Measure an active site" of M1, Chapter 12, and check it.

The rows are places of atoms in crystals, read from six entries of the Protein Data Bank (https://www.rcsb.org), whose data
are in the public domain (CC0). The coordinate files were downloaded from https://files.rcsb.org/download/<entry>.pdb on
2026-12-29. The places are in angstroms, as in the files; 10 angstroms are 1 nanometre.

  4CHA  bovine alpha-chymotrypsin at 1.68 angstroms, the first of its two molecules [@tsukada1985]
  1CHO  bovine alpha-chymotrypsin with a protein in its cleft that it cuts only slowly [@fujinaga1987]
  1HEW  hen lysozyme with three sugar units in its cleft [@cheetham1992]
  1H6M  hen lysozyme with a sugar joined to aspartate 52 [@vocadlo2001]
  2CBA  human carbonic anhydrase II at 1.54 angstroms [@hakansson1992]
  3D92  human carbonic anhydrase II with carbon dioxide in its pocket [@domsic2008]

atoms.csv, the atoms of the active sites:
  entry      entry of the Protein Data Bank
  chain      chain letter in the entry
  number     number of the residue in the entry
  residue    three-letter name of the residue, ZN for zinc, HOH for water, CO2 for carbon dioxide, NAG and G2F for sugar units
  atom       name of the atom: N, CA, C and O are the backbone, the other names are of the side chain
  x, y, z    place in angstroms

chains.csv, the course of the chains of 4CHA, 1HEW and 2CBA, for the drawings of the chapter:
  entry, chain, number   as above
  kind       H in an alpha helix, E in a strand, C elsewhere, from the HELIX and SHEET lines of the file
  x, y, z    place of the alpha carbon in angstroms
  u, v, w    direction from the backbone carbon to its oxygen, of length 1

Run: python fetch.py FOLDER    reads FOLDER/pdb-<entry>/<entry>.pdb and writes the extract, then SHA256SUMS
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

# entry: {chain: numbers of the residues}
SITES = {
    "4CHA": {"B": (16, 57, 102), "C": (189, 193, 194, 195, 214, 216, 226)},
    "1CHO": {"F": (57, 102), "G": (193, 195), "I": (18, 19)},
    "1HEW": {"A": (35, 52), "B": (1, 2, 3)},
    "1H6M": {"A": (35, 52)},
    "2CBA": {"A": (64, 94, 96, 106, 119, 199, 262, 263, 264, 292, 318)},
    "3D92": {"A": (64, 94, 96, 119, 199, 262, 301)},
}
CHAINS = {"4CHA": "ABC", "1HEW": "A", "2CBA": "A"}


def read(folder, entry):
    """The atoms of an entry (first model, first place of an atom with two), and its helices and strands."""
    atoms, parts = {}, []
    with open(os.path.join(folder, f"pdb-{entry}", f"{entry}.pdb"), encoding="ascii") as f:
        for line in f:
            if line.startswith("ENDMDL"):
                break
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
    sites, chains = [], []
    for entry, want in SITES.items():
        atoms, parts = read(folder, entry)
        for (chain, number, atom), (residue, xyz) in atoms.items():
            sugar = entry == "1H6M" and residue == "G2F"
            if number in want.get(chain, ()) or sugar:
                sites.append([entry, chain, number, residue, atom, *(f"{v:.3f}" for v in xyz)])
        for chain in CHAINS.get(entry, ""):
            for number in sorted({k[1] for k in atoms if k[0] == chain}):
                try:
                    ca, c, o = (atoms[chain, number, a][1] for a in ("CA", "C", "O"))
                except KeyError:
                    continue
                far = math.dist(c, o)
                kind = next((k for k, ch, a, b in parts if ch == chain and a <= number <= b), "C")
                way = [f"{(q - p) / far:.3f}" for p, q in zip(c, o)]
                chains.append([entry, chain, number, kind, *(f"{v:.3f}" for v in ca), *way])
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
