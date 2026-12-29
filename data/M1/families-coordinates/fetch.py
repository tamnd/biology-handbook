"""Write the extract of the structures of M1, Chapter 16, and check it.

The rows are coordinates of eight entries of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0).
The coordinate files were downloaded from https://files.rcsb.org/download/<code>.pdb on 2026-12-29.

  1MBN  myoglobin of the sperm whale [@watson1969]
  2DN2  human haemoglobin without oxygen, chains A (alpha) and B (beta) [@park2006]
  1GDJ  leghaemoglobin of the yellow lupin [@harutyunyan1995]
  4CHA  chymotrypsin of cattle, chains A, B and C [@tsukada1985]
  1GCI  subtilisin of Bacillus lentus [@kuhn1998]
  1YSC  carboxypeptidase Y of baker's yeast [@endrizzi1994]
  1HEW  lysozyme of the hen egg [@cheetham1992]
  1HML  human alpha-lactalbumin [@ren1993]

extract/backbone.csv     one row for each residue
  structure, chain, number, residue   PDB code, chain letter, residue number and three-letter name
  kind                                H helix, E strand, C other, from the HELIX and SHEET records of the entry
  x, y, z                             position of the alpha carbon in angstroms
  ox, oy, oz                          position of the oxygen of the peptide group in angstroms
extract/atoms.csv        haem groups, the histidine that holds the iron, the triads, and two side chains of 1HEW and 1HML
extract/matches.csv      pairs of residues that lie together when one chain is laid on the other, with the distance in angstroms

The rows were turned and shifted as one body: the globins lie on 1MBN and 1HML lies on 1HEW with the least squared distance of
the matched alpha carbons; 1GCI and 1YSC lie on 4CHA with the least squared distance of nine side-chain atoms of the triad.
All other rows are as deposited. A match starts from the alignment of the two sequences; then the chains are laid on each
other and matched again by distance (below 5 angstroms, in the order of both chains) until nothing changes.

Run: python fetch.py FOLDER    reads 1MBN.pdb and the others from FOLDER, writes extract/ and SHA256SUMS (needs numpy)
     python fetch.py --check   checks the files of extract/ against SHA256SUMS; writes nothing
"""

import csv
import hashlib
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHAINS = {"1MBN": "A", "2DN2": "AB", "1GDJ": "A", "4CHA": "ABC", "1GCI": "A", "1YSC": "A", "1HEW": "A", "1HML": "A"}
SIDE = {"1MBN": [("A", 93)], "2DN2": [("A", 87), ("B", 92)], "1GDJ": [("A", 97)], "4CHA": [("C", 195), ("B", 57), ("B", 102)],
        "1GCI": [("A", 221), ("A", 64), ("A", 32)], "1YSC": [("A", 146), ("A", 397), ("A", 338)], "1HEW": [("A", 35), ("A", 52)], "1HML": [("A", 33), ("A", 49)]}
NINE = [(0, "OG"), (1, "CG"), (1, "ND1"), (1, "CE1"), (1, "NE2"), (1, "CD2"), (2, "CG"), (2, "OD1"), (2, "OD2")]
ONE = dict(zip("ALA ARG ASN ASP CYS GLN GLU GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL".split(), "ARNDCQEGHILKMFPSTWYV"))


def read(folder, code):
    """The first model of an entry: residues by chain, haems, helices and strands."""
    res, haem, spans = {}, {}, []
    with open(os.path.join(folder, code + ".pdb"), encoding="ascii") as f:
        for l in f:
            if l.startswith("ENDMDL"):
                break
            if l.startswith("HELIX "):
                spans.append(("H", l[19], int(l[21:25]), int(l[33:37])))
            elif l.startswith("SHEET "):
                spans.append(("E", l[21], int(l[22:26]), int(l[33:37])))
            elif l[:6] in ("ATOM  ", "HETATM") and l[16] in " A":
                name, rn, ch, n = l[12:16].strip(), l[17:20].strip(), l[21], int(l[22:26])
                p = [float(l[30:38]), float(l[38:46]), float(l[46:54])]
                if l.startswith("ATOM") and rn in ONE and name[0] != "H":
                    res.setdefault(ch, {}).setdefault(n, (rn, {}))[1][name] = p
                elif rn == "HEM":
                    haem.setdefault(ch, {})[name] = p
    return res, haem, spans


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = True
        for line in open(sums, encoding="utf-8"):
            digest, name = line.split()
            good = good and hashlib.sha256(open(os.path.join(HERE, name), "rb").read()).hexdigest() == digest
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    import numpy as np

    spec = importlib.util.spec_from_file_location("globins", os.path.join(HERE, "..", "globins", "fetch.py"))
    globins = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(globins)
    got = {code: read(sys.argv[1], code) for code in CHAINS}

    def lay(a, b):
        """The turn and shift that lay the points a on b."""
        ma, mb = a.mean(0), b.mean(0)
        u, _, vt = np.linalg.svd((a - ma).T @ (b - mb))
        r = (u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt).T
        return r, mb - r @ ma

    def trace(code, ch):
        r = got[code][0][ch]
        keep = [n for n in sorted(r) if "CA" in r[n][1]]
        return keep, "".join(ONE[r[n][0]] for n in keep), np.array([r[n][1]["CA"] for n in keep])

    def path(d, gap=0.6):
        """Pairs in the order of both chains with the best sum of closeness."""
        s = 1 / (1 + (d / 3.5) ** 2)
        n, m = s.shape
        h, b = np.zeros((n + 1, m + 1)), np.zeros((n + 1, m + 1), int)
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                c = [h[i - 1, j - 1] + s[i - 1, j - 1], h[i - 1, j] - gap * (b[i - 1, j] == 0), h[i, j - 1] - gap * (b[i, j - 1] == 0)]
                b[i, j] = int(np.argmax(c))
                h[i, j] = c[b[i, j]]
        i, j, out = n, m, []
        while i and j:
            if b[i, j] == 0:
                out.append((i - 1, j - 1))
            i, j = i - (b[i, j] != 2), j - (b[i, j] != 1)
        return out[::-1]

    def match(a, b):
        """Lay chain a on chain b: the turn, and the matched pairs with their distances."""
        (na, sa, xa), (nb, sb, xb) = trace(*a), trace(*b)
        _, x, y = globins.align(sa, sb)
        i = j = 0
        pairs = []
        for p, q in zip(x, y):
            if p != "-" and q != "-":
                pairs.append((i, j))
            i, j = i + (p != "-"), j + (q != "-")
        for _ in range(30):
            r, t = lay(xa[[i for i, _ in pairs]], xb[[j for _, j in pairs]])
            d = np.linalg.norm((xa @ r.T + t)[:, None] - xb[None], axis=2)
            new = [(i, j) for i, j in path(d) if d[i, j] < 5]
            if new == pairs:
                break
            pairs = new
        rows = [[a[0], a[1], na[i], sa[i], b[0], b[1], nb[j], sb[j], round(float(d[i, j]), 2)] for i, j in pairs]
        rms = float(np.sqrt(np.mean([d[p] ** 2 for p in pairs])))
        print(*a, "on", *b, len(pairs), "pairs,", sum(q[3] == q[7] for q in rows), "identical, rmsd", round(rms / 10, 3), "nm,", sum(q[8] < 4 for q in rows), "below 0.4 nm")
        return (r, t), rows

    still, move, pairs = (np.eye(3), np.zeros(3)), {}, []
    for a, b in ((("2DN2", "A"), ("1MBN", "A")), (("2DN2", "B"), ("1MBN", "A")), (("1GDJ", "A"), ("1MBN", "A")), (("1HML", "A"), ("1HEW", "A"))):
        move[a], rows = match(a, b)
        pairs += rows
    pairs += match(("2DN2", "A"), ("2DN2", "B"))[1]

    def nine(code, swap=False):
        atoms = [got[code][0][ch][n][1] for ch, n in SIDE[code]]
        flip = {"OD1": "OD2", "OD2": "OD1"} if swap else {}
        return np.array([atoms[k][flip.get(name, name)] for k, name in NINE])

    for code in ("1GCI", "1YSC"):
        best = []
        for swap in (False, True):
            r, t = lay(nine(code, swap), nine("4CHA"))
            best.append((float(np.sqrt(((nine(code, swap) @ r.T + t - nine("4CHA")) ** 2).sum(1).mean())), swap, (r, t)))
        rms, swap, move[code, "A"] = min(best, key=lambda q: q[0])
        print(code, "triad on 4CHA: rmsd", round(rms / 10, 3), "nm, the two oxygens of the acid", "changed places" if swap else "as named")

    back, atoms = [], []
    for code, chains in CHAINS.items():
        res, haem, spans = got[code]
        for ch in chains:
            r, t = move.get((code, ch), still)

            def put(p, r=r, t=t):
                return [round(float(v), 3) for v in r @ np.array(p) + t]

            for n in sorted(res[ch]):
                name, at = res[ch][n]
                if "CA" not in at:
                    continue
                kind = "C"
                for k, c, i, j in spans:
                    if c in (ch, " ") and i <= n <= j:
                        kind = k
                back.append([code, ch, n, name, kind, *put(at["CA"]), *put(at.get("O", at["C"]))])
            groups = [("HEM", haem.get(ch) or haem.get(" ") or {})] if haem else []
            groups += [(f"{res[ch][n][0]} {n}", {k: p for k, p in res[ch][n][1].items() if k not in ("N", "C", "O")}) for c, n in SIDE[code] if c == ch]
            atoms += [[code, ch, g, k, "FE" if k == "FE" else k[0], *put(p)] for g, at in groups for k, p in at.items()]
    files = {
        "backbone.csv": (["structure", "chain", "number", "residue", "kind", "x", "y", "z", "ox", "oy", "oz"], back),
        "atoms.csv": (["structure", "chain", "group", "atom", "element", "x", "y", "z"], atoms),
        "matches.csv": (["structure", "chain", "number", "letter", "on_structure", "on_chain", "on_number", "on_letter", "distance"], pairs),
    }
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    lines = []
    for name, (head, rows) in files.items():
        dest = os.path.join(HERE, "extract", name)
        with open(dest, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        lines.append(f"{hashlib.sha256(open(dest, 'rb').read()).hexdigest()}  extract/{name}\n")
        print(len(rows), "rows in extract/" + name)
    with open(sums, "w", encoding="utf-8") as f:
        f.writelines(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
