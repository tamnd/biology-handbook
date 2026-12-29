"""P1, Chapter 3, fig:p1-03-sieve-tube (section 5). A sieve tube cut lengthwise with its companion cells, and a sieve plate from above. No scale."""

import numpy as np

from _p1_03 import PHLOEM, PHLOEM_LINE, SAP, around, box, lead, nucleus, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.45
X, HALF, TILT = 0.80, 0.36, 0.12
WALL = 0.11
PLATES = (0.42, 1.70, 2.98)
LOW, TOP = 0.04, 3.40


def mito(c, x, y, a):
    c.polygon(sh.place(sh.blob(0.052, 0.027, 0, n=18), (x, y), a), fill="white", color="ink", width=0.7)
    c.path(sh.place([(-0.03, -0.008), (-0.012, 0.012), (0.008, -0.012), (0.028, 0.010)], (x, y), a), color="ink", width=0.5)


@figure("p1-03-sieve-tube", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: a sieve tube cut lengthwise, with two whole cells and parts of two more. Oblique end walls with gaps separate them. The cells have a "
            "thin lining and no nucleus. A thick arrow for sugar runs down through the pores. To the right, a narrow companion cell with a large nucleus and many "
            "small oval mitochondria lies along each sieve element, joined to it by thin branched channels in the wall. Panel b: one sieve plate seen from above, a "
            "round wall with nineteen round pores, and one small companion cell with its nucleus at its edge.")
def sieve_tube(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    x0, x1 = X - HALF, X + HALF
    cx0, cx1 = x1 + WALL, x1 + WALL + 0.34
    c.polygon(box(x0 - 0.05, LOW, x0, TOP), fill=PHLOEM, color=None)
    c.polygon(box(x1, LOW, cx1 + 0.05, TOP), fill=PHLOEM, color=None)
    c.polygon(box(x0, LOW, x1, TOP), fill=SAP, color=None)
    c.segment((x0, LOW), (x0, TOP), color=PHLOEM_LINE, width=1.0)
    c.segment((x1, LOW), (x1, TOP), color=PHLOEM_LINE, width=1.0)
    for y in PLATES:
        a, b = np.array([x0, y - TILT]), np.array([x1, y + TILT])
        t, u = (b - a) / np.hypot(*(b - a)), np.linspace(0, 1, 12)
        n = np.array([-t[1], t[0]]) * 0.032
        for k in range(0, 11, 2):
            p, q = a + (b - a) * u[k], a + (b - a) * u[k + 1]
            c.polygon([p - n, q - n, q + n, p + n], fill=PHLOEM, color=PHLOEM_LINE, width=0.8)
    # the thin lining
    edges = [(LOW - 0.2, PLATES[0]), (PLATES[0], PLATES[1]), (PLATES[1], PLATES[2]), (PLATES[2], TOP + 0.2)]
    for lo, hi in edges:
        for x, s in ((x0 + 0.035, -1), (x1 - 0.035, 1)):
            a, b = max(lo + s * TILT * 0.9 + 0.07, LOW), min(hi + s * TILT * 0.9 - 0.07, TOP)
            if b > a:
                c.segment((x, a), (x, b), color="ink", width=0.6, dash="densely dashed")
    c.arrow((X, TOP - 0.10), (X, LOW + 0.04), color="ink", width=3.4)
    # the companion cells
    rs = sh.rng("p1-03-companion")
    for lo, hi, whole in ((LOW - 0.5, PLATES[0] + TILT, 0), (PLATES[0] + TILT, PLATES[1] + TILT, 1), (PLATES[1] + TILT, PLATES[2] + TILT, 1), (PLATES[2] + TILT, TOP + 0.5, 0)):
        a, b = max(lo + 0.03, LOW), min(hi - 0.03, TOP)
        r = 0.06 if whole else 0.0
        q = box(cx0, a, cx1, b)
        if whole:
            c.rounded_rect(cx0, a, cx1, b, r, fill="white", color=PHLOEM_LINE, width=1.0)
        else:
            c.polygon(q, fill="white", color=None)
            for x in (cx0, cx1):
                c.segment((x, a), (x, b), color=PHLOEM_LINE, width=1.0)
            y = b if lo < 0 else a
            c.segment((cx0, y), (cx1, y), color=PHLOEM_LINE, width=1.0)
        m = (cx0 + cx1) / 2
        if whole:
            y = (a + b) / 2 + 0.05
            nucleus(c, m, y, 0.105, 0.17)
            for k, u in enumerate(np.linspace(a + 0.09, y - 0.26, 5)):
                mito(c, m + (0.075 if k % 2 else -0.075), u, rs.uniform(50, 130))
            for k, u in enumerate(np.linspace(y + 0.26, b - 0.09, 5)):
                mito(c, m + (0.075 if k % 2 else -0.075), u, rs.uniform(50, 130))
        elif b - a > 0.2:
            for k, u in enumerate(np.linspace(a + 0.10, b - 0.10, 2 if b - a < 0.4 else 4)):
                mito(c, m + (0.075 if k % 2 else -0.075), u, rs.uniform(50, 130))
        if whole:
            for y in (a + 0.22, a + 0.92):
                k = x1 + 0.05
                c.segment((x1 - 0.01, y), (k, y), color="ink", width=1.8)
                for d in (-0.045, 0.0, 0.045):
                    c.path([(k, y), (cx0 + 0.01, y + d)], color="ink", width=0.8)
    lx = 1.92
    e = cx1 + 0.05
    for y, words, p in ((3.20, "sugar", None), (2.36, "nucleus", ((cx0 + cx1) / 2 + 0.09, 2.44)), (1.90, "companion cell", (e, 1.90)), (1.45, "channels", None), (1.12, "nucleus", None), (0.62, "mitochondria", None)):
        if p is not None:
            say(c, lx, y, words, pos="right")
            lead(c, (lx - 0.01, y), p)
    say(c, lx, 2.88, "sieve plate", pos="right")
    lead(c, (lx - 0.01, 2.88), (x1 - 0.05, 2.99 + 0.07))
    say(c, lx, 1.31, "channels", pos="right")
    lead(c, (lx - 0.01, 1.31), (x1 + 0.07, PLATES[0] + TILT + 0.03 + 0.92))
    say(c, lx, 0.75, "mitochondria", pos="right")
    lead(c, (lx - 0.01, 0.75), ((cx0 + cx1) / 2 + 0.09, 0.80))
    # the plate from above
    say(c, 3.22, H - 0.12, "(b)", pos="right")
    px, py, r = 4.10, 1.98, 0.70
    q = np.array([(1.02, -0.46), (1.30, -0.56), (1.36, -0.20), (1.18, 0.10), (1.055, 0.02)]) * r
    comp = sh.spline(q, 8, closed=True) + (px, py)
    c.polygon(sh.union([oval(px, py, r + 0.07), sh.offset(comp, 0.07)], 0.01), fill=PHLOEM, color=PHLOEM_LINE, width=0.8)
    c.circle((px, py), r, fill=tint("series2", 0.42), color=PHLOEM_LINE, width=1.0)
    pores = [(px, py)] + [tuple(around(px, py, 0.27, 60 * k)) for k in range(6)]
    pores += [tuple(around(px, py, 0.27 * (2 if k % 2 == 0 else 1.78), 30 * k)) for k in range(12)]
    assert len(pores) == 19
    for p in pores:
        c.circle(p, 0.085, fill="white", color=PHLOEM_LINE, width=0.9)
    c.polygon(comp, fill="white", color=PHLOEM_LINE, width=1.0)
    nucleus(c, *(comp.mean(axis=0) + (0.01, -0.03)), 0.065, 0.09)
    say(c, px, 0.92, "sieve plate from above")
    say(c, 3.75, 2.98, "pore")
    lead(c, (3.75, 2.87), around(px, py, 0.27 * 1.78, 90) + (-0.03, 0.02))
