"""P1, Chapter 3, fig:p1-03-celery-cut (section 1). A celery stalk cut across, and one rib enlarged. No scale."""

import numpy as np

from _p1_03 import (GROUND, PHLOEM, PHLOEM_LINE, STRAND, XYLEM_LINE, around, grid, lead, oval, row, say, soft, stalk, tissue, voronoi, w, MAIN)
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.42
X, Y, R = 1.12, 2.30, 1.02


def polar(r, t):
    return around(X, Y, r, t)


@figure("p1-03-celery-cut", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: a cut celery stalk as a thick bow, hollow side up, with nine ribs on the outer side. Under each rib lies a small pale strand, and "
            "further in lies one two-coloured spot, so that there are nine spots in a row. Panel b: one rib enlarged. From the bottom to the top lie one row of "
            "small skin cells, a strand of small cells with thick walls, some large round thin-walled cells, then a bundle with a cap of small phloem cells on the "
            "outer side and rows of wider thick-walled xylem cells on the inner side, all in a net of large round cells.")
def celery(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right")
    stalk(c, X, Y, R)
    say(c, X, 3.02, "hollow side")
    say(c, X, 2.30, "nine bundles")
    for t in (216, 270, 324):
        lead(c, (X + (t - 270) / 54 * 0.30, 2.19), polar(R - 0.29, t))
    say(c, X, 0.80, "strand in the rib")
    lead(c, (X, 0.91), polar(R - 0.03, 270))
    # the frame of the enlarged part
    t = np.linspace(260, 280, 9)
    a, b = polar(R + 0.075, 281), polar(R - 0.33, 281)
    z = [polar(R + 0.075, u) for u in t] + [polar(R - 0.33, u) for u in t[::-1]]
    c.polygon(z, color="ink", width=0.7, dash="densely dashed")
    x0, x1, y0, y1 = 2.36, 4.16, 0.06, 3.30
    c.path([a, (x0, y0)], color="muted", width=0.6)
    c.path([b, (x0, y1)], color="muted", width=0.6)
    # the rib
    say(c, 2.02, H - 0.12, "(b)", pos="right")
    m = (x0 + x1) / 2
    rim = sh.spline([(x0, 0.52), (x0 + 0.28, 0.37), (x0 + 0.62, 0.17), (m, 0.10), (x1 - 0.62, 0.17), (x1 - 0.28, 0.37), (x1, 0.52)], 12)
    body = np.vstack([rim, [(x1, y1), (x0, y1)]])
    c.polygon(body, fill=GROUND, color=None)
    inner = sh.offset(rim, -0.085, closed=False)
    region = np.vstack([inner, [(x1 + 0.2, y1 + 0.2), (x0 - 0.2, y1 + 0.2)]])
    strand = oval(m, 0.425, 0.46, 0.20)
    phl = sh.spline([(m - 0.40, 1.46), (m - 0.24, 1.18), (m, 1.09), (m + 0.24, 1.18), (m + 0.40, 1.46), (m + 0.2, 1.53), (m, 1.56), (m - 0.2, 1.53)], 8, closed=True)
    xyl = sh.spline([(m - 0.39, 1.55), (m - 0.2, 1.62), (m, 1.65), (m + 0.2, 1.62), (m + 0.39, 1.55), (m + 0.36, 1.95), (m + 0.23, 2.35), (m, 2.50), (m - 0.23, 2.35), (m - 0.36, 1.95)], 8, closed=True)
    tissue(c, region, 0.235, "rib", wall=0.008, holes=[sh.offset(strand, 0.05), sh.offset(phl, 0.07), sh.offset(xyl, 0.06)], edge=0.075, k=0.34, fill="white", width=0.7, clip=body, reach=1.3)
    # the narrow strand: thick walls
    c.polygon(strand, fill=STRAND, color=None)
    c.shapes([soft(q, 0.42) for q in voronoi(grid(strand, 0.066, "strand", edge=0.024), 0.014, 1.0)], fill="white", color=None, layer=MAIN)
    # phloem
    c.polygon(phl, fill="white", color=PHLOEM_LINE, width=0.7)
    c.shapes([soft(q, 0.2, 1) for q in voronoi(grid(phl, 0.058, "phl", edge=0.024, jitter=0.24), 0.004, 1.2)], fill=PHLOEM, color=PHLOEM_LINE, width=0.4, layer=MAIN)
    # xylem in rows that fan out from the inner end
    c.polygon(xyl, fill=tint("series1", 0.88), color=XYLEM_LINE, width=0.7)
    pipes = []
    for k in range(6):
        u = (k - 2.5) / 2.5
        for j in range(8):
            v = j / 7
            x = m + u * (0.31 - 0.20 * v ** 1.3)
            y = 1.70 + 0.69 * v - 0.055 * u * u * (1 - v)
            r = 0.051 - 0.025 * v
            if v < 0.99 or abs(u) < 0.7:
                pipes.append(sh.blob(r, r, 0.07, rs=sh.rng("pipe", k, j), n=12) + (x, y))
    c.shapes(pipes, fill="white", color=XYLEM_LINE, width=1.5, layer=MAIN)
    row(c, rim[::-1], 0.10, 0.085, "celery-skin")
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=0.6)
    for y, words, p in ((2.95, "large cells", (3.62, 2.95)), (2.02, "xylem", (m + 0.33, 1.95)), (1.32, "phloem", (m + 0.30, 1.34)), (0.62, "strand", (m + 0.36, 0.47)), (0.20, "skin", (m + 0.50, 0.305))):
        say(c, 4.30, y, words, pos="right")
        lead(c, (4.29, y), p)
