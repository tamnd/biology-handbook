"""G2, Chapter 8, fig:g2-08-large-subunit. The large part of a ribosome from the coordinates of 1FFK, and a count."""

import math

import numpy as np
from _g2_08 import CODE, POL, RNA, head, inch, lead, rows, say, tint  # noqa: F401
from bhb.figlib import figure

K = 0.0128  # inches for one angstrom
SLABS = 26


@figure(
    "g2-08-large-subunit",
    size=(5.35, 3.4),
    alt=(
        "Left: the large part of a ribosome drawn from its coordinates, 2,828 nucleotides as teal points and the paths of "
        "27 proteins in plum. The middle of the side toward the viewer is teal, and the plum paths lie round it. A circle "
        "of 2 nanometres round the marked place of the peptide bond holds no protein. Right: two rows of bars, counts in "
        "shells of 1 nanometre. Nucleotides: 7, 46, 140, 219, 357, 418, 443, 468, 395, 214, 95 and 26. Amino acids: 0, 0, 36, "
        "113, 248, 357, 565, 777, 682, 465, 286, 98 and 29."
    ))
def large_subunit(c):
    inch(c)
    part = {"rna": [], "protein": [], "centre": []}
    for r in rows("trna-and-ribosome", "large-subunit.csv"):
        part[r["part"]].append((r["chain"], int(r["number"]), *(float(r[k]) for k in "xyz")))
    rna = np.array([r[2:] for r in part["rna"]])
    small = np.array([r[2:] for r in part["rna"] if r[0] == "9"])
    protein = np.array([r[2:] for r in part["protein"]])
    centre = np.array(part["centre"][0][2:])
    mid = rna.mean(axis=0)
    ez = (centre - mid) / np.linalg.norm(centre - mid)
    ey = small.mean(axis=0) - mid
    ey = ey - (ey @ ez) * ez
    ey = ey / np.linalg.norm(ey)
    ex = np.cross(ey, ez)
    flat = np.stack([ex, ey], axis=1)
    q = (np.vstack([rna, protein]) - mid) @ flat * K
    o = np.array([1.52, 1.7]) - (q.max(axis=0) + q.min(axis=0)) / 2

    def put(p):
        return (np.asarray(p) - mid) @ flat * K + o

    deep = (rna - mid) @ ez
    lo, hi = deep.min() - 1, deep.max() + 1
    t = np.linspace(0, 2 * math.pi, 9)[:-1]
    ring = 3.6 * K * np.stack([np.cos(t), np.sin(t)], axis=1)
    # the paths of the proteins, in pieces of four amino acids
    pieces = []
    chain = part["protein"]
    for k in range(0, len(chain) - 1):
        a, b = chain[k], chain[k + 1]
        if a[0] == b[0] and np.linalg.norm(np.subtract(a[2:], b[2:])) < 4.6:
            pieces.append((float((np.add(a[2:], b[2:]) / 2 - mid) @ ez), put([a[2:], b[2:]])))
    edges = np.linspace(lo, hi, SLABS + 1)
    for s in range(SLABS):
        near = s / (SLABS - 1)
        # one path for every colour of a slab; dots that touch are drawn in four turns so that no hole appears
        here = np.flatnonzero((deep >= edges[s]) & (deep < edges[s + 1]))
        for turn in range(5):
            some = here[turn::5]
            if len(some):
                c.shapes([put(rna[i]) + ring for i in some], fill=tint(RNA, 0.72 - 0.62 * near), color="white", width=0.25, spline=False)
        low = -1e9 if s == 0 else edges[s]
        top = 1e9 if s == SLABS - 1 else edges[s + 1]
        some = [p for z, p in pieces if low <= z < top]
        if some:
            c.shapes(some, color=tint(POL, 0.5 - 0.5 * near), width=1.7, closed=False, spline=False, cap="round")
    u = put(centre)
    c.circle(u, 20 * K, fill=None, color="white", width=3.0)
    c.circle(u, 20 * K, fill=None, color="ink", width=1.4)
    c.circle(u, 0.05, fill="ink", color="white", width=0.8)
    # the count
    x, w = 3.22, 0.16
    for y, name, col, pts, words in ((1.98, "nucleotides", RNA, rna, 0), (0.42, "amino acids", POL, protein, 1)):
        far = np.linalg.norm(pts - centre, axis=1) / 10
        count = np.histogram(far, bins=np.arange(0, 14))[0]
        for k, n in enumerate(count):
            if n:
                c.polygon([(x + k * w, y), (x + (k + 0.86) * w, y), (x + (k + 0.86) * w, y + n * 0.00138), (x + k * w, y + n * 0.00138)], fill=tint(col, 0.2), color=col, width=0.4)
        c.segment((x, y), (x + 13 * w, y), color="ink", width=0.8)
        for m in (0, 2, 4, 6, 8, 10, 12):
            c.segment((x + m * w, y), (x + m * w, y - 0.045), color="ink", width=0.6)
            say(c, x + m * w, y - 0.15, str(m), size="footnotesize")
        head(c, x, y + 1.2, name, pos="right", gap=0, color=col)
    say(c, x + 6.5 * w, 0.06, "distance in nm")
