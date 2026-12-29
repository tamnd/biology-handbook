"""Write the extract of the data lab "Open a synthase" of M2, Chapter 12, and check it.

The rows are places of atoms in a crystal, read from the entry 2VZ8 of the Protein Data Bank (https://www.rcsb.org), whose
data are in the public domain (CC0): fatty acid synthase from the milk gland of a pig, at 3.22 angstroms [@maier2008]. The
file was downloaded from https://files.rcsb.org/download/2VZ8.pdb on 2026-12-29. The places are in angstroms, as in the
file; 10 angstroms are 1 nanometre. The file has two chains, A and B, and in both the last two parts of the enzyme, the
carrier part and the part that cuts off the finished chain, are missing, because they were not seen in the crystal.

trace.csv, the course of the two chains, for the drawings of the chapter:
  chain      A or B
  number     number of the residue
  x, y, z    place of the alpha carbon in angstroms

sites.csv, one atom for each active site, for the lab:
  chain      A or B
  site       KS joins the two chains, MAT loads the two-carbon pieces, KR takes the first pair of electrons from NADPH, DH
             takes out the water, ER takes the second pair of electrons; END is the last residue seen, where the carrier
             part would follow
  number     number of the residue
  residue    three-letter name of the residue
  atom       name of the atom
  x, y, z    place in angstroms
In ER no single residue is known to do the work. Threonine 1654 stands there as a mark, for its side chain is the nearest
atom of the protein to the working end of NADP in the entry 2VZ9 of the same enzyme.

Run: python fetch.py FOLDER    reads FOLDER/pdb-2VZ8/2VZ8.pdb and writes the extract, then SHA256SUMS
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
FILES = ("trace.csv", "sites.csv")
SITES = [("KS", 161, "SG"), ("MAT", 581, "OG"), ("DH", 878, "NE2"), ("ER", 1654, "OG1"), ("KR", 2034, "OH"), ("END", 2113, "CA")]


def read(folder):
    """The atoms of the entry; of an atom with two places the first."""
    atoms = {}
    with open(os.path.join(folder, "pdb-2VZ8", "2VZ8.pdb"), encoding="ascii") as f:
        for line in f:
            if line.startswith("ATOM  ") and line[16] in " A":
                key = (line[21], int(line[22:26]), line[12:16].strip())
                atoms.setdefault(key, (line[17:20].strip(), tuple(float(line[i : i + 8]) for i in (30, 38, 46))))
    return atoms


def build(folder):
    atoms = read(folder)
    trace = [[ch, n, *(f"{v:.3f}" for v in xyz)] for (ch, n, name), (_, xyz) in sorted(atoms.items()) if name == "CA"]
    sites = []
    for ch in "AB":
        for site, n, name in SITES:
            residue, xyz = atoms[ch, n, name]
            sites.append([ch, site, n, residue, name, *(f"{v:.3f}" for v in xyz)])
    return {
        "trace.csv": text(["chain", "number", "x", "y", "z"], trace),
        "sites.csv": text(["chain", "site", "number", "residue", "atom", "x", "y", "z"], sites),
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
