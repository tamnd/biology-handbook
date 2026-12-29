"""Write the outlines of the complexes of the human respiratory chain, seen along the membrane, and check them.

The outlines come from six entries of the Protein Data Bank (https://www.rcsb.org), which is in the public domain (CC0).
The files were downloaded from https://files.rcsb.org/download/ on 2026-12-29 (<code>.pdb, and 8H9S.cif.gz).

  5XTD  human complex I [@guo2017]
  8GS8  human complex II [@du2023]
  5XTE  human complex III, a pair of two equal halves [@guo2017]
  5Z62  human complex IV [@zong2018]
  8H9S  human ATP synthase, state 1 [@lai2023]
  3ZCF  human cytochrome c, chain A [@rajagopal2013]

The place of the membrane is the one of the database OPM [@lomize2012]: fetch.py lays the entry on the turned copy that OPM
keeps (https://opm-assets.storage.googleapis.com/pdb/<code>.pdb) and reads the two planes there. No coordinate of OPM is kept.
Cytochrome c floats in water and has no plane; its centre is at 0.

Each entry is turned about the line that crosses the membrane until its picture is widest. Then the program draws a disc
of radius 0.3 nm on each atom that is not hydrogen, closes gaps narrower than about 0.4 nm and follows the edge.

extract/outlines.csv     points of the edges, in nanometres
  structure, ring, x, y  ring 0 is the outer edge, 1 and more are holes; x along the membrane, y up into the matrix, 0 in its middle
extract/groups.csv       the groups that carry electrons, as one point each
  structure, group, chain, x, y, z   centre of the metal atoms, or of the ring of a flavin; z towards the reader
extract/sizes.csv        structure, residues, chains, width, above, below, half
  width in nm; above and below: reach of the atoms over and under the middle of the membrane; half: half of its thickness in OPM

Run: python fetch.py FOLDER    reads FOLDER/pdb and FOLDER/opm, writes extract/ and SHA256SUMS (needs numpy and contourpy)
     python fetch.py --check   checks the files of extract/ against SHA256SUMS; writes nothing
"""

import csv
import gzip
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODES = ("5XTD", "8GS8", "5XTE", "5Z62", "8H9S", "3ZCF")
CARRY = {"FMN": "FMN", "FAD": "FAD", "SF4": "4Fe-4S", "F3S": "3Fe-4S", "FES": "2Fe-2S", "HEM": "haem", "HEC": "haem c", "HEA": "haem a", "CU": "Cu", "CUA": "CuA"}


def atoms(folder, code):
    """Rows of the first model: record, atom, group, chain, number, x, y, z. Hydrogen is left out."""
    out = []
    cif = os.path.join(folder, "pdb", code + ".cif.gz")
    if os.path.exists(cif):
        with gzip.open(cif, "rt", encoding="utf-8") as f:
            for l in f:
                if l.startswith(("ATOM", "HETATM")):
                    p = l.split()
                    if p[2] != "H":
                        out.append((p[0], p[3].strip('"'), p[5], p[18], p[16], float(p[10]), float(p[11]), float(p[12])))
        return out
    return lines(os.path.join(folder, "pdb", code + ".pdb"))


def lines(name):
    out = []
    with open(name, encoding="ascii", errors="replace") as f:
        for l in f:
            if l.startswith("ENDMDL"):
                break
            if l[:6] in ("ATOM  ", "HETATM") and l[16] in " A1" and l[76:78].strip() != "H":
                out.append((l[:6].strip(), l[12:16].strip(), l[17:20].strip(), l[21], l[22:26].strip(), float(l[30:38]), float(l[38:46]), float(l[46:54])))
    return out


def main():
    sums = os.path.join(HERE, "SHA256SUMS")
    if "--check" in sys.argv[1:]:
        good = True
        for line in open(sums, encoding="utf-8"):
            digest, name = line.split()
            good = good and hashlib.sha256(open(os.path.join(HERE, name), "rb").read()).hexdigest() == digest
        print("The extract is as the script wrote it." if good else "The extract differs from the script.")
        return 0 if good else 1

    import contourpy
    import numpy as np

    folder = sys.argv[1]

    def spread(mask, n):
        """The mask made wider by a disc of n cells."""
        out = np.zeros_like(mask)
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                if i * i + j * j <= n * n:
                    out |= np.roll(np.roll(mask, i, 0), j, 1)
        return out

    def thin(p, tol):
        """Fewer points on a line, none moved by more than tol."""
        a, b = p[0], p[-1]
        n = np.hypot(*(b - a))
        v = p - a
        d = np.hypot(v[:, 0], v[:, 1]) if n == 0 else np.abs(v[:, 0] * (b - a)[1] - v[:, 1] * (b - a)[0]) / n
        i = int(np.argmax(d))
        if d[i] <= tol or len(p) < 3:
            return np.array([a, b])
        return np.vstack([thin(p[: i + 1], tol)[:-1], thin(p[i:], tol)])

    outline, groups, sizes = [], [], []
    for code in CODES:
        a = [q for q in atoms(folder, code) if q[2] != "HOH"]
        if code == "3ZCF":
            a = [q for q in a if q[3] == "A"]
        xyz = np.array([q[5:] for q in a])
        half = 0.0
        if code != "3ZCF":
            b = lines(os.path.join(folder, "opm", code.lower() + ".pdb"))
            half = max(q[7] for q in b if q[2] == "DUM") / 10
            here = {q[3:5]: q[5:] for q in a if q[1] == "CA" and q[0] == "ATOM"}
            there = {q[3:5]: q[5:] for q in b if q[1] == "CA" and q[0] == "ATOM"}
            both = [k for k in here if k in there]
            p, q = np.array([here[k] for k in both]), np.array([there[k] for k in both])
            mp, mq = p.mean(0), q.mean(0)
            u, _, vt = np.linalg.svd((p - mp).T @ (q - mq))
            r = (u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt).T
            xyz = (xyz - mp) @ r.T + mq
            xyz = xyz * [1, -1, -1]          # half a turn, so that the matrix is up
        else:
            xyz = xyz - xyz.mean(0)
        solid = np.array([q[0] == "ATOM" or q[2] in CARRY for q in a])
        best = max(range(0, 180, 2), key=lambda t: np.ptp(xyz[solid] @ [np.cos(np.radians(t)), np.sin(np.radians(t)), 0]))
        if code == "5XTD":                  # the arm of complex I to the left
            s = xyz[solid] @ [np.cos(np.radians(best)), np.sin(np.radians(best)), 0]
            high = xyz[solid][:, 2] > 60
            best += 180 * (s[high].mean() > s.mean())
        t = np.radians(best)
        turn = np.array([[np.cos(t), np.sin(t), 0], [0, 0, 1], [np.sin(t), -np.cos(t), 0]])
        p = xyz @ turn.T / 10
        mid = (p[solid][:, 0].min() + p[solid][:, 0].max()) / 2
        p[:, 0] -= mid
        cell, edge = 0.1, 2.0
        lo = p[solid][:, :2].min(0) - edge
        n = np.ceil((p[solid][:, :2].max(0) + edge - lo) / cell).astype(int)
        mask = np.zeros(n, bool)
        ij = np.round((p[solid][:, :2] - lo) / cell).astype(int)
        mask[ij[:, 0], ij[:, 1]] = True
        mask = spread(mask, 5)
        mask = ~spread(~mask, 2)
        soft = mask.astype(float)
        for _ in range(4):
            soft = (soft + np.roll(soft, 1, 0) + np.roll(soft, -1, 0) + np.roll(soft, 1, 1) + np.roll(soft, -1, 1)) / 5
        rings = []
        for c in contourpy.contour_generator(z=soft.T).lines(0.5):
            c = np.asarray(c) * cell + lo
            area = 0.5 * abs(np.sum(c[:-1, 0] * c[1:, 1] - c[1:, 0] * c[:-1, 1]))
            if area > 1.0:
                k = len(c) // 2
                rings.append((area, np.vstack([thin(c[: k + 1], 0.06)[:-1], thin(c[k:], 0.06)])))
        rings.sort(key=lambda r: -r[0])
        for k, (_, c) in enumerate(rings):
            outline += [[code, k, round(float(x), 2), round(float(y), 2)] for x, y in c]
        seen = {}
        for q, xy in zip(a, p):
            if q[2] in CARRY:
                metal = q[1].startswith(("FE", "CU")) or (q[2] in ("FMN", "FAD") and q[1] in ("N5", "N10"))
                if metal:
                    seen.setdefault((q[2], q[3], q[4]), []).append(xy)
        for (g, ch, _), v in sorted(seen.items()):
            groups.append([code, CARRY[g], ch, *[round(float(w), 2) for w in np.mean(v, 0)]])
        pro = {(q[3], q[4]) for q in a if q[0] == "ATOM" and q[1] == "CA"}
        y = p[solid][:, 1]
        sizes.append([code, len(pro), len({c for c, _ in pro}), round(float(np.ptp(p[solid][:, 0])), 1), round(float(y.max()), 1), round(float(-y.min()), 1), round(half, 2)])
        print(sizes[-1], len(rings), "rings", best)
    files = {
        "outlines.csv": (["structure", "ring", "x", "y"], outline),
        "groups.csv": (["structure", "group", "chain", "x", "y", "z"], groups),
        "sizes.csv": (["structure", "residues", "chains", "width", "above", "below", "half"], sizes),
    }
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    out = []
    for name, (head, rows) in files.items():
        dest = os.path.join(HERE, "extract", name)
        with open(dest, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
        out.append(f"{hashlib.sha256(open(dest, 'rb').read()).hexdigest()}  extract/{name}\n")
        print(len(rows), "rows in extract/" + name)
    with open(sums, "w", encoding="utf-8") as f:
        f.writelines(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
