"""G2, Chapter 8, fig:g2-08-wobble-pairs. Two measured pairs of 1EHZ, and the rules of Crick (1966)."""

import numpy as np
from _g2_08 import BASE, CODE, PALE, head, inch, lines, rows, say, tile, tint  # noqa: F401
from bhb.figlib import BACK, figure

K = 0.208  # inches for one angstrom
SIX = {"G": ["N1", "C2", "N3", "C4", "C5", "C6"], "C": ["N1", "C2", "N3", "C4", "C5", "C6"], "U": ["N1", "C2", "N3", "C4", "C5", "C6"]}
FIVE = ["C4", "C5", "N7", "C8", "N9"]


def base(c, at, kind):
    fill = tint({"G": "series3", "C": "series4", "U": "series2"}[kind], 0.72)
    c.polygon([at[a] for a in SIX[kind]], fill=fill, color=fill, width=0.4, layer=BACK)
    if kind == "G":
        c.polygon([at[a] for a in FIVE], fill=fill, color=fill, width=0.4, layer=BACK)
    names = [a for a in at if a not in ("P", "C4'")]
    for i, a in enumerate(names):
        for b in names[i + 1 :]:
            if np.linalg.norm(at[a] - at[b]) < 1.72 * K:
                c.segment(at[a], at[b], color="ink", width=1.0)
    for a in names:
        if a[0] in "NO" and a != ("N9" if kind == "G" else "N1"):
            c.circle(at[a], 0.066, n=20, fill="white", color="white", width=0.2)
            c.text(at[a], a[0], size="footnotesize")
    c.circle(at["C1'"], 0.055, n=20, fill="ink", color="white", width=0.5)


@figure(
    "g2-08-wobble-pairs",
    size=(5.35, 3.5),
    alt=(
        "Left: two measured base pairs from the same tRNA. The usual pair G3 with C70 has three hydrogen bonds. The pair G4 "
        "with U69 has two, and the U has slid sideways. The distances between the sugars are 1.07 and 1.05 nanometres. "
        "Right: a table of five rows. The first letter of an anticodon and the third letters of a codon that it reads: C "
        "reads G. A reads U. U reads A and G. G reads U and C. Inosine reads U, C and A."
    ))
def wobble_pairs(c):
    inch(c)
    atoms, name = {}, {}
    for r in rows("trna-and-ribosome", "trna-phe.csv"):
        n = int(r["number"])
        name[n] = r["residue"]
        atoms.setdefault(n, {})[r["atom"]] = np.array([float(r[k]) for k in "xyz"])
    for (i, j), top, bonds, words in (
        ((3, 70), 3.38, (("O6", "N4"), ("N1", "N3"), ("N2", "O2")), "1.07"),
        ((4, 69), 1.72, (("O6", "N3"), ("N1", "O2")), "1.05"),
    ):
        flat = np.array([p for n in (i, j) for a, p in atoms[n].items() if a not in ("P", "C4'")])
        mid = (atoms[i]["C1'"] + atoms[j]["C1'"]) / 2
        _, _, axes = np.linalg.svd(flat - flat.mean(axis=0))
        z = axes[2]
        ex = atoms[j]["C1'"] - atoms[i]["C1'"]
        ex = ex - (ex @ z) * z
        ex = ex / np.linalg.norm(ex)
        ey = np.cross(z, ex)
        if (atoms[i]["O6"] - atoms[i]["N2"]) @ ey < 0:
            ey = -ey
        ups = [(p - mid) @ ey for n in (i, j) for a, p in atoms[n].items() if a not in ("P", "C4'")]
        o = np.array([1.38, top - 0.07 - K * max(ups)])
        at = {n: {a: o + K * np.array([(p - mid) @ ex, (p - mid) @ ey]) for a, p in atoms[n].items()} for n in (i, j)}
        for a, b in bonds:
            u, v = at[i][a], at[j][b]
            d = (v - u) / np.linalg.norm(v - u)
            c.segment(u + 0.08 * d, v - 0.08 * d, color="ink", width=1.1, dash="dashed")
        base(c, at[i], "G")
        base(c, at[j], name[j])
        g = np.mean([at[i][a] for a in SIX["G"]], axis=0)
        h = np.mean([at[j][a] for a in SIX[name[j]]], axis=0)
        c.text(g, r"\textbf{G}")
        c.text(h, r"\textbf{" + name[j] + "}")
        p, q = at[i]["C1'"], at[j]["C1'"]
        low = top - 0.07 - K * (max(ups) - min(ups)) - 0.18
        c.path([(p[0], low), (q[0], low)], color="ink", width=0.7)
        for u in (p, q):
            c.segment((u[0], low - 0.05), (u[0], low + 0.05), color="ink", width=0.7)
        c.text(((p[0] + q[0]) / 2, low - 0.12), rf"\strut {words}~nm")
        say(c, p[0] - 0.12, top - 0.08, f"G{i}, {name[j]}{j}", pos="right", gap=0)
    # the rules
    x, dy = 3.55, 0.44
    top = 2.8
    lines(c, (x, top + 0.42), "first letter|of the|anticodon")
    lines(c, (x + 1.25, top + 0.42), "third letter|of the|codon")
    c.segment((x - 0.5, top - 0.04), (x + 1.85, top - 0.04), color="ink", width=0.7)
    for k, (a, bs) in enumerate((("C", "G"), ("A", "U"), ("U", "AG"), ("G", "UC"), ("I", "UCA"))):
        v = top - 0.32 - dy * k
        tile(c, x, v, a, w=0.26, h=0.28, k=PALE if a == "I" else None)
        c.arrow((x + 0.22, v), (x + 0.68, v), color="muted", width=1.1)
        for m, b in enumerate(bs):
            tile(c, x + 0.92 + 0.32 * m, v, b, w=0.26, h=0.28)
