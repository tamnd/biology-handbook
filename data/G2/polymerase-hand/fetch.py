"""Write the extract for the figure "The hand of a polymerase" of G2, Chapter 3, and check it.

The rows are places of atoms from entry 3KTQ of the Protein Data Bank (https://www.rcsb.org), whose data are in the public
domain (CC0): the large fragment of the DNA polymerase of the bacterium Thermus aquaticus, with a template, a primer and
the next triphosphate, at 2.3 angstroms [@li1998]. The primer ends with a sugar that has no OH at its 3' carbon, so the
reaction stands still. The file was downloaded from https://files.rcsb.org/download/3KTQ.pdb on 2026-12-29.

extract/atoms.csv
  part      polymerase, primer, template, triphosphate or magnesium
  number    number of the residue in the entry
  residue   name of the residue in the entry
  atom      CA (one for each residue of the polymerase); P, C1', C3' and N1 or N9 of the DNA; all atoms of the triphosphate
  x, y, z   place in angstroms, as in the file; 10 angstroms are 1 nanometre

Run: python fetch.py 3ktq.pdb   reads the coordinate file, writes the extract, then SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS, and writes nothing
The script needs only the Python standard library and no network.
"""

import csv
import hashlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SUMS = os.path.join(HERE, "SHA256SUMS")
PATH = os.path.join(HERE, "extract", "atoms.csv")
PURINES = {"DA", "DG"}


def rows(path):
    with open(path, encoding="ascii") as f:
        for line in f:
            if line[:6] not in ("ATOM  ", "HETATM") or line[16] not in " A":
                continue
            atom, residue, chain, number = line[12:16].strip(), line[17:20].strip(), line[21], line[22:26].strip()
            place = [line[30:38].strip(), line[38:46].strip(), line[46:54].strip()]
            if residue == "MG":
                part = "magnesium"
            elif residue == "DCT":
                part = "triphosphate"
            elif chain == "A" and atom == "CA" and line.startswith("ATOM"):
                part = "polymerase"
            elif chain in "BC" and residue != "HOH" and atom in ("P", "C1'", "C3'", "N9" if residue in PURINES else "N1"):
                part = "primer" if chain == "B" else "template"
            else:
                continue
            yield [part, number, residue, atom, *place]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--check":
        with open(PATH, "rb") as f, open(SUMS, encoding="utf-8") as g:
            same = g.read() == f"{hashlib.sha256(f.read()).hexdigest()}  extract/atoms.csv\n"
        print("The extract agrees with SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        return 0 if same else 1
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(["part", "number", "residue", "atom", "x", "y", "z"])
    out.writerows(rows(sys.argv[1]))
    data = buf.getvalue().encode("utf-8")
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/atoms.csv\n")
    print(f"{data.count(10) - 1} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
