"""P1, Chapter 3, fig:p1-03-four-walls (section 3). Four kinds of plant cell, cut across: thin walls, thick corners, thick all round, nearly all wall. No scale."""

import numpy as np

from _p1_03 import GROUND, GROUND_LINE, box, cut, grid, grow, nucleus, soft, voronoi, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 1.62
S = box(0, 0, 1, 1)
OUT = box(-0.45, -0.45, 1.45, 1.45)
WET = tint("wall", 0.45)
DRY = tint("ink", 0.62)


def show(c, name):
    c.view(-0.02, 1.02, -0.02, 1.02)
    c.caption = name


def frame(c):
    c.polygon(S, color="ink", width=0.9)


def rect(q):
    """The part of a round convex cell in the square."""
    for m, n in (((0, 0), (-1, 0)), ((0, 0), (0, -1)), ((1, 1), (1, 0)), ((1, 1), (0, 1))):
        if len(q) > 2:
            q = cut(np.asarray(q, float), np.array(m, float), np.array(n, float))
    return q


def put(c, q, **kw):
    q = rect(q)
    if len(q) > 2:
        c.polygon(q, **kw)


@figure("p1-03-four-walls", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four square panels of cells, all cut across. Panel a, thin walls: large round cells with thin walls, small air gaps between them, and a nucleus in "
            "some. Panel b, thick corners: small cells whose walls are thick at the corners and thin between them, with living contents. Panel c, thick all "
            "round: small many-sided cells with a wall so thick that a small round hole is left. Panel d, nearly all wall: larger rounded cells with a wall of "
            "many thin layers, a tiny hole in the middle and fine canals that lead from the hole outwards.")
def four_walls(a, b, d, e):
    show(a, "thin walls")
    show(b, "thick corners")
    show(d, "thick all round")
    show(e, "nearly all wall")
    # parenchyma
    cells = voronoi(grid(OUT, 0.40, "par", jitter=0.12), 0.012)
    for k, q in enumerate(cells):
        put(a, soft(q, 0.36, 3), fill=GROUND, color=GROUND_LINE, width=1.1)
        m = q.mean(axis=0) + (0.09, -0.08)
        if k % 2 == 0 and 0.08 < m[0] < 0.92 and 0.08 < m[1] < 0.92:
            nucleus(a, *m, 0.042, 0.036)
    # collenchyma
    b.polygon(S, fill=WET, color=None)
    cells = voronoi(grid(OUT, 0.235, "col", jitter=0.12), 0.022)
    for k, q in enumerate(cells):
        put(b, soft(q, 0.42, 3), fill="white", color=GROUND_LINE, width=0.6)
        m = q.mean(axis=0) + (0.02, 0.01)
        if k % 3 == 0 and 0.06 < m[0] < 0.94 and 0.06 < m[1] < 0.94:
            nucleus(b, *m, 0.03, 0.026)
    # fibres
    d.polygon(S, fill=DRY, color=None)
    cells = voronoi(grid(OUT, 0.205, "fib", jitter=0.12), 0.0)
    for q in cells:
        put(d, q, fill=DRY, color="ink", width=0.7)
        put(d, soft(grow(q, 0.34), 0.3, 3), fill="white", color="ink", width=0.5)
    # stone cells
    cells = voronoi(grid(OUT, 0.42, "stone", jitter=0.10), 0.010, 1.4)
    rs = sh.rng("p1-03-canals")
    for q in cells:
        e.shapes([soft(q, 0.22, 2)], fill=DRY, color="ink", width=0.9, layer=2, clip=S)
        e.shapes([soft(grow(q, s), 0.24, 2) for s in np.linspace(0.90, 0.28, 8)], color=tint("ink", 0.30), width=0.35, layer=2, clip=S)
        m = q.mean(axis=0)
        if not (0.0 < m[0] < 1.0 and 0.0 < m[1] < 1.0):
            continue
        ring = sh.resample(soft(q, 0.22, 2), n=48, closed=True)
        for k in range(0, 48, 6):
            p = ring[(k + rs.randint(0, 3)) % 48]
            far = m + (p - m) * 0.93
            if (far > 0.01).all() and (far < 0.99).all():
                e.path([m, m + (p - m) * 0.5 + rs.uniform(-0.008, 0.008, 2), far], color="ink", width=0.55)
        put(e, sh.blob(0.030, 0.024, 0.15, rs=rs, n=14) + m, fill="white", color="ink", width=0.7)
    for c in (a, b, d, e):
        frame(c)
