"""Write the extract of the structures of M1, Chapter 5, and check it.

The rows are coordinates of six entries of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0).
The coordinate files were downloaded from https://files.rcsb.org/download/<code>.pdb on 2026-12-29.

  1MBN  myoglobin of the sperm whale [@watson1969]
  2DN2  human haemoglobin without oxygen, chains A, B, C, D [@park2006]
  4AKE  adenylate kinase of Escherichia coli without substrate, chain A [@muller1996]
  1AKE  the same enzyme with the inhibitor Ap5A, chain A [@muller1992]
  1FHA  ferritin, human H chain, one of its 24 chains, with the 24 turns that build the shell [@lawson1991]
  1TIT  one domain of human titin, solution structure, first model [@improta1996]

extract/backbone.csv     one row for each residue
  structure, chain, number, residue   PDB code, chain letter, residue number and three-letter name
  kind                                H helix, E strand, C other, from the HELIX and SHEET records of the entry
  segment                             the letter A to H of the helix in 1MBN; CORE, NMP or LID in 4AKE and 1AKE; else empty
  x, y, z                             position of the alpha carbon in angstroms
  ox, oy, oz                          position of the oxygen of the peptide group in angstroms
extract/atoms.csv        the haem groups, two histidines of 1MBN and the inhibitor of 1AKE, one row for each atom
extract/ferritin-turns.csv   the 24 turns (REMARK 350) of 1FHA: three rows of a matrix and a shift for each
extract/myoglobin.csv    the table of the data lab: alpha carbons of 1MBN in nanometres, with the helix letter

The rows of 4AKE were turned and shifted as one body so that its CORE (residues 1 to 29, 60 to 121 and 160 to 214) lies on
the CORE of 1AKE with the least squared distance. All other rows are as deposited.

Run: python fetch.py FOLDER    reads 1MBN.pdb and the others from FOLDER, writes extract/ and SHA256SUMS (needs numpy)
     python fetch.py --check   checks the files of extract/ against SHA256SUMS and counts the rows; writes nothing
"""

import csv
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHAINS = [("1MBN", "A"), ("2DN2", "A"), ("2DN2", "B"), ("2DN2", "C"), ("2DN2", "D"), ("4AKE", "A"), ("1AKE", "A"),
          ("1FHA", "A"), ("1TIT", "A")]
ROWS = {"backbone.csv": 153 + 141 + 146 + 141 + 146 + 214 + 214 + 172 + 89, "myoglobin.csv": 153, "ferritin-turns.csv": 72}


def part(number):
    """The part of adenylate kinase that holds a residue."""
    return "LID" if 122 <= number <= 159 else "NMP" if 30 <= number <= 59 else "CORE"


def read(folder, code):
    """The first model of an entry: residues by chain, other groups, helices, strands and turns."""
    res, het, spans, turns = {}, [], [], []
    with open(os.path.join(folder, code + ".pdb"), encoding="ascii") as f:
        for l in f:
            if l.startswith("ENDMDL"):
                break
            if l.startswith("HELIX "):
                spans.append(("H", l[19], int(l[21:25]), int(l[33:37]), l[11:14].strip()))
            elif l.startswith("SHEET "):
                spans.append(("E", l[21], int(l[22:26]), int(l[33:37]), ""))
            elif l.startswith("REMARK 350   BIOMT"):
                turns.append([float(v) for v in l[23:].split()])
            elif l[:6] in ("ATOM  ", "HETATM") and l[16] in " A":
                name, rn, ch, n = l[12:16].strip(), l[17:20].strip(), l[21], int(l[22:26])
                p = [float(l[30:38]), float(l[38:46]), float(l[46:54])]
                el = l[76:78].strip() or ("Fe" if name == "FE" else name[0])
                if l.startswith("ATOM"):
                    res.setdefault(ch, {}).setdefault(n, (rn, {}))[1][name] = (el, p)
                elif rn in ("HEM", "AP5"):
                    het.append((ch, rn, name, el.capitalize(), p))
    return res, het, spans, turns


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = True
        for line in open(sums, encoding="utf-8"):
            digest, name = line.split()
            data = open(os.path.join(HERE, name), "rb").read()
            count = data.count(b"\n") - 1
            want = ROWS.get(os.path.basename(name), count)
            good = good and hashlib.sha256(data).hexdigest() == digest and count == want
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    import numpy as np

    folder = sys.argv[1]
    got = {code: read(folder, code) for code in dict.fromkeys(c for c, _ in CHAINS)}

    def ca(code, keep):
        r = got[code][0]["A"]
        return np.array([r[n][1]["CA"][1] for n in sorted(r) if keep(n)])

    a, b = (ca(c, lambda n: n <= 214 and part(n) == "CORE") for c in ("4AKE", "1AKE"))
    ma, mb = a.mean(0), b.mean(0)
    u, _, vt = np.linalg.svd((a - ma).T @ (b - mb))
    turn = (u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt).T

    def place(code, p):
        return [round(float(v), 3) for v in (turn @ (np.array(p) - ma) + mb if code == "4AKE" else p)]

    back, small, atoms = [], [], []
    for code, ch in CHAINS:
        res, het, spans, _ = got[code]
        for n in sorted(res[ch]):
            name, at = res[ch][n]
            if "CA" not in at:
                continue
            kind, seg = "C", ""
            for k, c, i, j, tag in spans:
                if c in (ch, " ") and i <= n <= j:
                    kind = k
                    seg = tag[0] if code == "1MBN" else ""
            if code in ("4AKE", "1AKE"):
                seg = part(n)
            back.append([code, ch, n, name, kind, seg, *place(code, at["CA"][1]), *place(code, at.get("O", at["C"])[1])])
            if code == "1MBN":
                small.append([n, name, seg, *(f"{v / 10:.3f}" for v in at["CA"][1])])
                if n in (64, 93):
                    atoms += [[code, ch, f"HIS {n}", k, e, *p] for k, (e, p) in at.items() if k not in ("N", "C", "O")]
        atoms += [[code, ch, rn, k, e, *p] for c, rn, k, e, p in het if c in (ch, " ")]
    turns = got["1FHA"][3]
    shift = [[i // 3 + 1, "xyz"[i % 3], *row[-4:]] for i, row in enumerate(turns)]
    files = {
        "backbone.csv": (["structure", "chain", "number", "residue", "kind", "segment", "x", "y", "z", "ox", "oy", "oz"], back),
        "atoms.csv": (["structure", "chain", "group", "atom", "element", "x", "y", "z"], atoms),
        "ferritin-turns.csv": (["turn", "row", "m1", "m2", "m3", "shift"], shift),
        "myoglobin.csv": (["residue_number", "residue", "helix", "x_nm", "y_nm", "z_nm"], small),
    }
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    lines = []
    for name, (head, rows) in files.items():
        path = os.path.join(HERE, "extract", name)
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        lines.append(f"{hashlib.sha256(open(path, 'rb').read()).hexdigest()}  extract/{name}\n")
        print(len(rows), "rows in extract/" + name)
    with open(sums, "w", encoding="utf-8") as f:
        f.writelines(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
