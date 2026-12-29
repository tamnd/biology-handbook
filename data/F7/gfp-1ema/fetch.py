"""Write the extract of the data set "Green fluorescent protein" of F7, Chapter 8, and check it.

The input is the coordinate file 1EMA of the Protein Data Bank (https://files.rcsb.org/download/1EMA.pdb), read on 2026-12-29:
green fluorescent protein of the jellyfish Aequorea victoria with threonine in place of serine 65, at 0.19 nm [@ormo1996]. Protein
Data Bank files are free of all copyright restrictions (CC0 1.0). The file stays out of git. The extract keeps the atoms that the
figures of the chapter draw.

extract/gfp-1ema.csv: one row for each atom, 247 rows.
  part      chain (the alpha carbon of each residue in the file) or light (the 22 atoms of the light-making group)
  number    number of the residue in the entry; the light-making group, made from residues 65, 66 and 67, has the number 66
  residue   three-letter code; CRO is the light-making group and MSE a methionine with selenium in place of sulfur
  atom      name of the atom in the entry
  element   symbol of the element
  x_nm, y_nm, z_nm   position in nanometres
  strand    for the chain only: the number 1 to 11 of the strand, in the order of the SHEET records of the entry, or a hyphen

The file has no hydrogen atoms. It has no residues 1 and 230 to 238, which gave no clear picture in the crystal.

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
NAME = "gfp-1ema.csv"


def read(path):
    """The atoms of the file, the first position of each, and the strand of each residue."""
    out, seen, strand = [], set(), {}
    with open(path, encoding="ascii") as fh:
        for line in fh:
            if line[:6] == "SHEET ":
                for n in range(int(line[22:26]), int(line[33:37]) + 1):
                    strand[n] = int(line[7:10])
            if line[:6] not in ("ATOM  ", "HETATM"):
                continue
            res, num, atom = line[17:20].strip(), int(line[22:26]), line[12:16].strip()
            if (res, num, atom) in seen:
                continue
            seen.add((res, num, atom))
            xyz = tuple(float(line[30 + 8 * i:38 + 8 * i]) for i in range(3))
            out.append((res, num, atom, line[76:78].strip().capitalize(), xyz))
    return out, strand


def text(path):
    rows, strand = read(path)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["part", "number", "residue", "atom", "element", "x_nm", "y_nm", "z_nm", "strand"])
    for res, n, a, e, xyz in rows:
        at = [f"{v / 10:.4f}" for v in xyz]
        if res == "CRO":
            w.writerow(["light", n, res, a, e, *at, ""])
        elif a == "CA" and res != "HOH":
            w.writerow(["chain", n, res, a, e, *at, strand.get(n, "-")])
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
    path = sys.argv[1] if len(sys.argv) > 1 else "1EMA.pdb"
    if not os.path.exists(path):
        urllib.request.urlretrieve("https://files.rcsb.org/download/1EMA.pdb", path)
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
