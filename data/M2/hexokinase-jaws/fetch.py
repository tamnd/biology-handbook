"""Write the extract of coordinates of hexokinase of M2, Chapter 4, and check it.

The rows are places of atoms in crystals, read from three entries of the Protein Data Bank (https://www.rcsb.org), whose
data are in the public domain (CC0). The coordinate files were downloaded from
https://files.rcsb.org/download/<entry>.pdb on 2026-12-29. The places are in angstroms, as in the files; 10 angstroms
are 1 nanometre.

  1IG8  hexokinase PII (also called B) of baker's yeast, no sugar, 2.2 angstroms [@kuser2000]
  3B8A  hexokinase PI (also called A) of baker's yeast with glucose, 2.95 angstroms [@kuser2008]
  1HKG  hexokinase A of baker's yeast, 3.5 angstroms [@steitz1981]; the crystal was grown with glucose, but the file
        holds no atom of the sugar

chains.csv, the course of the chains:
  entry      entry of the Protein Data Bank
  chain      chain letter in the entry
  number     number of the residue in the entry; 1IG8 and 3B8A count alike, 1HKG counts in its own way
  lobe       S small lobe (residues 77 to 210 of 1IG8 and 3B8A), L large lobe; empty for 1HKG
  x, y, z    place of the alpha carbon in angstroms

atoms.csv, the glucose of 3B8A:
  entry, chain, number, x, y, z   as above
  residue    BGC, glucose in the beta ring
  atom       name of the atom in the entry

The border of the lobes is the choice of this repository: these are the residues that move when the two chains are laid
on each other.

Run: python fetch.py FOLDER    reads FOLDER/pdb-<entry>/<entry>.pdb and writes the extract, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
FILES = ("atoms.csv", "chains.csv")
CHAINS = {"1IG8": "A", "3B8A": "X", "1HKG": "A"}
SUGAR = ("3B8A", "X", "BGC")
SMALL = range(77, 211)


def build(folder):
    atoms, chains = [], []
    for entry, chain in CHAINS.items():
        with open(os.path.join(folder, f"pdb-{entry}", f"{entry}.pdb"), encoding="ascii") as f:
            for line in f:
                if line[:6] not in ("ATOM  ", "HETATM") or line[21] != chain or line[16] not in " A":
                    continue
                atom, residue, number = line[12:16].strip(), line[17:20].strip(), int(line[22:26])
                xyz = [f"{float(line[i : i + 8]):.3f}" for i in (30, 38, 46)]
                if line.startswith("ATOM") and atom == "CA":
                    lobe = "" if entry == "1HKG" else "S" if number in SMALL else "L"
                    chains.append([entry, chain, number, lobe, *xyz])
                elif (entry, chain, residue) == SUGAR:
                    atoms.append([entry, chain, number, residue, atom, *xyz])
    return {
        "atoms.csv": text(["entry", "chain", "number", "residue", "atom", "x", "y", "z"], atoms),
        "chains.csv": text(["entry", "chain", "number", "lobe", "x", "y", "z"], chains),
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
