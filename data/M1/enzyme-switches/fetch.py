"""Write the extract of coordinates of M1, Chapter 15, and check it.

The rows are places of atoms in crystals, read from eight entries of the Protein Data Bank (https://www.rcsb.org), whose
data are in the public domain (CC0). The coordinate files were downloaded from
https://files.rcsb.org/download/<entry>.pdb on 2026-12-29. The places are in angstroms, as in the files; 10 angstroms
are 1 nanometre.

  3PSG  pig pepsinogen at 1.65 angstroms [@hartsuck1992]
  4PEP  pig pepsin at 1.8 angstroms [@sielecki1990]
  6AT1  aspartate transcarbamoylase of E. coli with no ligand [@stevens1990]
  5AT1  the same enzyme with CTP [@stevens1990]
  1D09  the same enzyme with a molecule like both substrates (PALA) at 2.1 angstroms [@jin1999]
  1GPB  glycogen phosphorylase b of rabbit muscle at 1.9 angstroms [@acharya1991]
  1GPA  glycogen phosphorylase a of rabbit muscle at 2.9 angstroms, the first of its two dimers [@barford1991]
  2PTN  bovine trypsin at 1.55 angstroms [@walter1982]

chains.csv, the course of the chains:
  entry      entry of the Protein Data Bank
  chain      chain letter in the entry; P is the pro part of pepsinogen, numbered from 1 to 44 as in the entry
  number     number of the residue in the entry
  kind       H in an alpha helix, E in a strand, C elsewhere, from the HELIX and SHEET lines of the file
  x, y, z    place of the alpha carbon in angstroms
  u, v, w    direction from the backbone carbon to its oxygen, of length 1 (3PSG and 4PEP only)

atoms.csv, atoms of a few places that the chapter measures:
  entry, chain, number, x, y, z   as above
  residue    three-letter name of the residue; SEP is a serine with a phosphate group, PAL is PALA
  atom       name of the atom in the entry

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

CHAINS = {"3PSG": "PA", "4PEP": "A", "6AT1": "ABCD", "1D09": "ABCD", "1GPB": "A", "1GPA": "AB"}
RIBBON = ("3PSG", "4PEP")

# entry: {chain: numbers of the residues}
SITES = {
    "3PSG": {"P": (36,), "A": (1, 32, 215)},
    "4PEP": {"A": (1, 32, 215)},
    "5AT1": {"B": (155,), "D": (155,)},
    "1D09": {"A": (1311,), "C": (1312,)},
    "1GPA": {"A": (14, 43, 69), "B": (14, 43, 69)},
    "2PTN": {"A": (16, 194)},
}


def read(folder, entry):
    """The atoms of an entry (first model, first place of an atom with two), and its helices and strands."""
    atoms, parts = {}, []
    with open(os.path.join(folder, f"pdb-{entry}", f"{entry}.pdb"), encoding="ascii") as f:
        for line in f:
            if line.startswith("ENDMDL"):
                break
            if line.startswith("HELIX"):
                parts.append(("H", line[25].strip() or line[19], int(line[21:25]), int(line[33:37])))
            elif line.startswith("SHEET"):
                parts.append(("E", line[26].strip() or line[21], int(line[22:26]), int(line[33:37])))
            elif line[:6] in ("ATOM  ", "HETATM") and line[16] in " A" and line[76:78].strip() != "H":
                key = (line[26].strip() or line[21], int(line[22:26]), line[12:16].strip())
                xyz = tuple(float(line[i : i + 8]) for i in (30, 38, 46))
                atoms.setdefault(key, (line[17:20].strip(), xyz))
    return atoms, parts


def build(folder):
    sites, chains = [], []
    for entry in dict.fromkeys([*CHAINS, *SITES]):
        atoms, parts = read(folder, entry)
        want = SITES.get(entry, {})
        for (chain, number, atom), (residue, xyz) in atoms.items():
            if number in want.get(chain, ()) and residue != "HOH":
                sites.append([entry, chain, number, residue, atom, *(f"{v:.3f}" for v in xyz)])
        for chain in CHAINS.get(entry, ""):
            for number in sorted({k[1] for k in atoms if k[0] == chain and k[2] == "CA"}):
                ca = atoms[chain, number, "CA"][1]
                way = ["", "", ""]
                if entry in RIBBON:
                    c, o = atoms[chain, number, "C"][1], atoms[chain, number, "O"][1]
                    way = [f"{(q - p) / math.dist(c, o):.3f}" for p, q in zip(c, o)]
                kind = next((k for k, ch, a, b in parts if ch == chain and a <= number <= b), "C")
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
