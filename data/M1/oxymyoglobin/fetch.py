"""Write the extract of the data set "Oxymyoglobin" of M1, Chapter 8, and check it.

The input is the coordinate file 1MBO of the Protein Data Bank (https://files.rcsb.org/download/1MBO.pdb), read on 2026-12-28:
myoglobin of the sperm whale with oxygen on its haem, at 0.16 nm [@phillips1980]. Protein Data Bank files are free of all copyright
restrictions (CC0 1.0). The file stays out of git. The extract keeps the atoms that the figures of the chapter draw.

extract/oxymyoglobin.csv: one row for each atom, 526 rows.
  part      chain (alpha carbon, carbon and oxygen of the backbone of all 153 residues), side (the side chains of phenylalanine 43,
            histidine 64, valine 68 and histidine 93), haem, or oxygen (the bound O2)
  number    number of the residue in the entry
  residue   three-letter code
  atom      name of the atom in the entry
  element   symbol of the element
  x_nm, y_nm, z_nm   position in nanometres
  helix     for the chain only: the letter A to H of the helix, from the HELIX records of the entry, or a hyphen

An atom with two positions in the file counts with the first position. The file has no hydrogen atoms.

Run: python fetch.py FILE       reads FILE, downloads it when it is not there, writes extract/ and SHA256SUMS
     python fetch.py --check    checks the extract against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "oxymyoglobin.csv"
SIDES = {43, 64, 68, 93}
BACK = {"N", "CA", "C", "O"}


def atoms(path):
    out, seen = [], set()
    with open(path, encoding="ascii") as fh:
        for line in fh:
            if line[:6] not in ("ATOM  ", "HETATM"):
                continue
            res, num, atom = line[17:20].strip(), int(line[22:26]), line[12:16].strip()
            if (res, num, atom) in seen:
                continue
            seen.add((res, num, atom))
            xyz = tuple(float(line[30 + 8 * i:38 + 8 * i]) for i in range(3))
            element = line[76:78].strip().capitalize() or atom[0]
            out.append((res, num, atom, element, xyz))
    return out


def helices(path):
    """The letter of the helix for each residue in one, from the HELIX records of the entry."""
    out = {}
    with open(path, encoding="ascii") as fh:
        for line in fh:
            if line[:6] == "HELIX ":
                for n in range(int(line[21:25]), int(line[33:37]) + 1):
                    out[n] = line[11:14].strip()
    return out


def text(path):
    rows = atoms(path)
    ca = {n for r, n, a, e, xyz in rows if a == "CA" and n <= 153}
    coil = helices(path)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["part", "number", "residue", "atom", "element", "x_nm", "y_nm", "z_nm", "helix"])
    for res, n, a, e, xyz in rows:
        at = [f"{v / 10:.4f}" for v in xyz]
        if n in ca and a in ("CA", "C", "O"):
            w.writerow(["chain", n, res, a, e, *at, coil.get(n, "-")])
        if n in SIDES and a not in BACK:
            w.writerow(["side", n, res, a, e, *at, ""])
        if res == "HEM":
            w.writerow(["haem", n, res, a, e, *at, ""])
        if res == "OXY":
            w.writerow(["oxygen", n, res, a, e, *at, ""])
    return buf.getvalue().encode("utf-8")


def line(data):
    return f"{hashlib.sha256(data).hexdigest()}  extract/{NAME}\n"


def main():
    out, sums = os.path.join(HERE, "extract", NAME), os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        with open(out, "rb") as f, open(sums, encoding="utf-8") as g:
            same = line(f.read()) == g.read()
        print("The extract agrees with SHA256SUMS." if same else "The extract differs from SHA256SUMS.")
        return 0 if same else 1
    path = sys.argv[1] if len(sys.argv) > 1 else "1MBO.pdb"
    if not os.path.exists(path):
        urllib.request.urlretrieve("https://files.rcsb.org/download/1MBO.pdb", path)
    data = text(path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    with open(sums, "w", encoding="utf-8") as f:
        f.write(line(data))
    print(data.count(b"\n") - 1, "rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
