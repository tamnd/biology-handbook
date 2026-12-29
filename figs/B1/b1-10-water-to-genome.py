"""B1, Chapter 10, fig:b1-10-water-to-genome (section 5). Cells of three kinds, their DNA in short pieces, the longer pieces, and the heaps."""

import math

import numpy as np

from _b1_10 import oval, rod, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.40
KINDS = [tint("ink", 0.10), tint("ink", 0.58), "accent"]


def far(p, others, d):
    return all(math.hypot(p[0] - q[0], p[1] - q[1]) > d for q in others)


def places(rs, n, d, x, y, inside=lambda p: True):
    out = []
    for _ in range(20000):
        p = (rs.uniform(*x), rs.uniform(*y))
        if inside(p) and far(p, out, d):
            out.append(p)
            if len(out) == n:
                break
    assert len(out) == n
    return out


def drop(c):
    y = 0.60
    c.polygon(sh.spline([(1.26, 1.24), (1.02, 1.03), (0.60, 0.80), (0.52, 0.42), (0.88, 0.10), (1.26, 0.05), (1.64, 0.10), (2.00, 0.42), (1.92, 0.80), (1.50, 1.03), (1.26, 1.24)], 8), fill=tint("muted", 0.90), color="ink", width=1.1)
    rs = sh.rng("b1-10", "drop-3")
    for k, p in enumerate(places(rs, 15, 0.168, (0.6, 1.95), (0.15, 1.0), lambda p: ((p[0] - 1.26) / 0.60) ** 2 + ((p[1] - 0.50) / 0.36) ** 2 < 1)):
        a = rs.uniform(0, 180)
        if k % 3 == 0:
            rod(c, *p, 0.165, 0.07, a, fill=KINDS[0], width=0.5)
        elif k % 3 == 1:
            c.polygon(oval(*p, 0.052), fill=KINDS[1], color="ink", width=0.5)
        else:
            rod(c, *p, 0.175, 0.05, a, bend=0.16, fill=KINDS[2], width=0.5)
    return y


@figure("b1-10-water-to-genome", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="A strip of four panels. Panel a: a drop of water with cells of three kinds, rods, balls and bent rods, in three shades. Panel b: many short lines in the three shades, mixed "
            "and in all directions. Panel c: short lines that overlap in steps, and below them one longer line for each group. Panel d: three heaps of longer lines, sorted by shade, and "
            "one heap closed to a ring.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, 2.52, 0, 1.28)
    drop(a)
    a.caption = "a sample with three kinds of cells"

    rs = sh.rng("b1-10", "reads")
    for k, p in enumerate(places(rs, 42, 0.165, (0.25, 2.27), (0.12, 1.18))):
        t = rs.uniform(0, math.pi)
        v = np.array([math.cos(t), math.sin(t)]) * 0.075
        b.segment(np.array(p) - v, np.array(p) + v, color=KINDS[k % 3], width=2.0)
    b.caption = "their DNA, read in short pieces"

    for k, (x, y) in enumerate(((0.16, 1.18), (0.80, 0.78), (0.44, 0.38))):
        for j in range(5):
            d.segment((x + 0.26 * j, y - 0.05 * (j % 3)), (x + 0.26 * j + 0.40, y - 0.05 * (j % 3)), color=KINDS[k], width=1.6)
        d.segment((x, y - 0.21), (x + 1.44, y - 0.21), color=KINDS[k], width=3.2)
    d.caption = "overlaps make longer pieces"

    for k, x in enumerate((0.45, 1.26)):
        e.polygon(oval(x, 0.64, 0.37, 0.52), fill="white", color="muted", width=0.8)
        for j, (u, long) in enumerate(((0.03, 0.34), (-0.03, 0.46), (0.02, 0.54), (-0.01, 0.40), (0.02, 0.32))):
            y = 0.64 + 0.15 * (2 - j)
            e.segment((x + u - long / 2, y), (x + u + long / 2, y), color=KINDS[k], width=3.2)
    e.polygon(oval(2.07, 0.64, 0.37, 0.52), fill="white", color="muted", width=0.8)
    e.circle((2.07, 0.64), 0.25, color=KINDS[2], width=3.2)
    e.caption = "sorted into heaps, one a full ring"
