"""G2, Chapter 4, fig:g2-04-trpa-fold. The alpha chain of tryptophan synthase, drawn from the alpha carbons of the entry 1WQ5
(Nishio and others, 2005), and the same chain as a straight line."""

import numpy as np
from _g2_04 import CODE, HOT, head, inch, rows, tint
from bhb.figlib import figure

S = 0.053  # inches for one angstrom
POCKET = (49, 175, 177, 211, 213, 234, 235)
WORD = {49: -1, 175: 1, 177: 1, 183: 1, 211: 1, 213: 1, 234: -1, 235: -1}  # the side of the label


def unit(v):
    return v / np.linalg.norm(v)


def fine(pts, m=5):
    p = np.array(pts, float)
    for _ in range(2):
        p[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(p) - 2):
        for t in np.arange(m) / m:
            a, b, c, d = p[i - 1 : i + 3]
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.array([*out, p[-2]])


def mark(c, q, x, y, n, side):
    p = (x - 0.05 * side, y)
    c.path([p, q], color="white", width=2.2)
    c.path([p, q], color="ink", width=0.6)
    c.text((x, y), str(n), pos="right" if side > 0 else "left", gap=0)


def shade(n):
    return tint("#33415E", 0.78 - 0.78 * (n - 1) / 267)


@figure(
    "g2-04-trpa-fold",
    size=(5.3, 3.6),
    alt=(
        "Panel a: the protein chain as a winding tube that gets darker from the first to the last amino acid. Seven orange balls, "
        "49, 175, 177, 211, 213, 234 and 235, crowd round a hollow in the middle, and an eighth ball, 183, lies outside this ring. "
        "Panel b: the same chain as a straight line with the same balls: 49 far to the left, the others in the right half."
    ))
def trpa_fold(c):
    inch(c)
    ca = {int(r["number"]): np.array([float(r[k]) for k in "xyz"]) for r in rows("trpa-fold", "trace.csv")}
    mid = np.mean(list(ca.values()), axis=0)
    hole = np.mean([ca[n] for n in POCKET], axis=0)
    ring = np.array([ca[n] for n in POCKET]) - hole
    ez = np.linalg.svd(ring)[2][2]  # across the ring of balls, so that it is seen from the front
    ez = ez if ez @ (hole - mid) > 0 else -ez
    ex = unit((ca[183] - hole) - (ca[183] - hole) @ ez * ez)
    rot = np.array([ex, np.cross(ez, ex), ez])
    at = np.array([2.6, 1.85])

    def put(p):
        return at + S * (np.atleast_2d(p) - mid) @ rot[:2].T

    parts, run = [], []
    ids = sorted(ca)
    for a0, b0 in zip([None, *ids], [*ids, None], strict=True):
        if a0 is not None and (b0 is None or b0 - a0 > 1):
            p = fine([ca[n] for n in run])
            z = (p - mid) @ rot[2]
            for k in range(0, len(p) - 1, 5):
                parts.append((z[k : k + 6].mean(), run[min(k // 5, len(run) - 1)], put(p[k : k + 7])))
            run = []
        run.append(b0)
    for _, n, p in sorted(parts, key=lambda t: t[0]):
        c.path(p, color="white", width=5.0)
        c.path(p, color=shade(n), width=3.0)
    for n in sorted((*POCKET, 183), key=lambda n: (ca[n] - mid) @ rot[2]):
        q = put(ca[n])[0]
        c.circle(q, 0.085, fill=HOT if n != 183 else tint(HOT, 0.55), color="white", width=0.9)
    order = sorted(WORD, key=lambda n: put(ca[n])[0][1])
    for side in (-1, 1):
        group = [n for n in order if WORD[n] == side]
        ys = {n: at[1] + 0.05 + 0.34 * (k - (len(group) - 1) / 2) for k, n in enumerate(group)}
        for n in group:
            mark(c, put(ca[n])[0], at[0] + 2.0 * side, ys[n], n, side)
    head(c, 0.0, 3.2, "(a)", pos="right")
    head(c, 0.0, -0.02, "(b)", pos="right")
    y, x0, wide = -0.18, 0.35, 4.8
    for k in range(48):
        c.segment((x0 + wide * k / 48, y), (x0 + wide * (k + 1.1) / 48, y), color=shade(1 + 267 * k / 48), width=3.4)
    fan = {49: 49, 175: 157, 177: 172, 183: 187, 211: 205, 213: 220, 234: 238, 235: 253}
    for n, m in fan.items():
        u, v = x0 + wide * n / 268, x0 + wide * m / 268
        c.path([(u, y), (u, y - 0.09), (v, y - 0.2)], color="ink", width=0.6)
        c.circle((u, y), 0.065, fill=HOT if n != 183 else tint(HOT, 0.55), color="white", width=0.7)
        c.text((v, y - 0.29), str(n), gap=0)
