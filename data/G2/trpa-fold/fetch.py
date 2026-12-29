"""Write the extract for the figure "Far in the chain, near in the fold" of G2, Chapter 4, and check it.

The rows are places of atoms from entry 1WQ5 of the Protein Data Bank (https://www.rcsb.org), whose data are in the public
domain (CC0): the alpha chain of tryptophan synthase of Escherichia coli, without its partner chain, at 2.3 angstroms
[@nishio2005]. The file was downloaded from https://files.rcsb.org/download/1WQ5.pdb on 2026-12-29.

extract/trace.csv
  number    place of the amino acid in the chain, with the first methionine as number 1, as in the entry
  residue   three letters of the amino acid
  x, y, z   place of its alpha carbon in angstroms, as in the file; 10 angstroms are 1 nanometre
Residues 57 to 64 and 184 to 185 are missing, because the crystal does not show them.

Run: python fetch.py 1wq5.pdb   reads the coordinate file, writes the extract, then SHA256SUMS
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
PATH = os.path.join(HERE, "extract", "trace.csv")


def rows(path):
    with open(path, encoding="ascii") as f:
        for line in f:
            if line.startswith("ENDMDL"):
                return
            if line[:6] != "ATOM  " or line[21] != "A" or line[16] not in " A" or line[12:16].strip() != "CA":
                continue
            yield [line[22:26].strip(), line[17:20], line[30:38].strip(), line[38:46].strip(), line[46:54].strip()]


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    if sys.argv[1] == "--check":
        with open(PATH, "rb") as f, open(SUMS, encoding="utf-8") as g:
            same = g.read() == f"{hashlib.sha256(f.read()).hexdigest()}  extract/trace.csv\n"
        print("The extract agrees with SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        return 0 if same else 1
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(["number", "residue", "x", "y", "z"])
    out.writerows(rows(sys.argv[1]))
    data = buf.getvalue().encode("utf-8")
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    with open(PATH, "wb") as f:
        f.write(data)
    with open(SUMS, "w", encoding="utf-8") as f:
        f.write(f"{hashlib.sha256(data).hexdigest()}  extract/trace.csv\n")
    print(f"{data.count(10) - 1} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
