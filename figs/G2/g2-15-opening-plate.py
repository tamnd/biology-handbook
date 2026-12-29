"""G2, Chapter 15, fig:g2-15-opening-plate (index.md). A film of RNA words on a lit table, as in the years before 1977."""

import numpy as np

from _g2_15 import FAINT, GREY, inch, oval, spots, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
SKIN = tint("membrane", 0.62)
DARK = tint("ink", 0.22)
SHEET = [(0.98, 0.72), (3.86, 0.62), (3.50, 2.90), (1.36, 2.96)]


def onto(quad):
    """The map of the unit square onto a four-sided sheet that lies in depth."""
    src = [(0, 0), (1, 0), (1, 1), (0, 1)]
    a, b = [], []
    for (u, v), (x, y) in zip(src, quad, strict=True):
        a += [[u, v, 1, 0, 0, 0, -u * x, -v * x], [0, 0, 0, u, v, 1, -u * y, -v * y]]
        b += [x, y]
    h = np.append(np.linalg.solve(np.array(a, float), np.array(b, float)), 1).reshape(3, 3)

    def f(u, v):
        p = h @ np.array([u, v, 1.0])
        return p[:2] / p[2]

    return f


def band(pts, wide):
    return sh.tube(sh.resample(sh.spline(np.array(pts, float), 16), n=40), wide)


@figure("g2-15-opening-plate", size=(W, H), aspect="equal",
        alt="A dark room. A slanted glass table shines from below. On it lies a large sheet of film with about forty dark spots, spread out like the wings of a bird. A hand holds a round lens over two of "
            "the spots. Two broken circles on the film mark places where a spot is missing. A pencil and a list of short words lie at the right edge.")
def plate(c):
    inch(c, W, H)
    c.path([(0, 0), (W, 0), (W, H), (0, H)], closed=True, fill=DARK, color=None)
    # the lit table: a frame, the glass and its glow
    c.path([(0.10, 0.22), (5.19, 0.22), (4.46, 3.22), (0.84, 3.22)], closed=True, fill=tint("ink", 0.40), color="ink", width=1.2)
    c.path([(0.10, 0.22), (5.19, 0.22), (5.19, 0.06), (0.10, 0.06)], closed=True, fill=tint("ink", 0.05), color="ink", width=1.2)
    glass = [(0.36, 0.38), (4.93, 0.38), (4.29, 3.10), (1.00, 3.10)]
    c.path(glass, closed=True, fill=tint("membrane", 0.86), color="ink", width=0.8)
    mid = np.mean(glass, axis=0)
    c.path(mid + (np.array(glass) - mid) * 0.93, closed=True, fill=tint("membrane", 0.95), color=None)
    # the film
    c.path(SHEET, closed=True, fill=tint("muted", 0.70), color="ink", width=1.4)
    f = onto(SHEET)
    place = spots(3, 40)
    for a, b, r in place:
        p = f(a, b)
        s = 0.72 + 0.28 * (1 - b)
        c.path(oval(*p, 0.050 * r * s, 0.040 * r * s, 26), closed=True, fill="ink", color=None)
    for a, b in ((0.335, 0.46), (0.72, 0.20)):
        c.path(oval(*f(a, b), 0.11, 0.09, 40), closed=True, color="accent", width=1.5, dash="densely dashed")
    for u, v in ((0.03, 0.03), (0.97, 0.03), (0.97, 0.97), (0.03, 0.97)):
        c.path(oval(*f(u, v), 0.030, 0.024, 16), closed=True, fill=tint("membrane", 0.86), color="ink", width=0.5)
    # the list and the pencil
    paper = [(4.02, 0.98), (4.62, 0.98), (4.32, 2.42), (3.84, 2.42)]
    c.path(paper, closed=True, fill="white", color=GREY, width=0.8)
    g = onto(paper)
    rs = sh.rng("list", 2)
    for k in range(11):
        v = 0.90 - 0.075 * k
        u = 0.12
        for _ in range(int(rs.randint(4, 9))):
            c.path([g(u, v), g(u + 0.055, v)], color="ink", width=1.1)
            u += 0.09
    c.path(band([(3.92, 0.50), (4.66, 0.78)], 0.085), closed=True, fill="energy", color="ink", width=0.8)
    c.path([(3.94, 0.465), (3.91, 0.545), (3.78, 0.445)], closed=True, fill=FAINT, color="ink", width=0.7)
    # the hand with the lens, from the right
    q = np.array([2.94, 1.98])
    c.path(band([q + (0.27, -0.13), (3.42, 1.73), (3.86, 1.52)], 0.10), closed=True, fill=tint("ink", 0.30), color="ink", width=0.9)
    c.path(oval(*q, 0.33, 0.30, 60), closed=True, fill=tint("water", 0.93), color="ink", width=3.2)
    c.path(oval(q[0] - 0.12, q[1] + 0.04, 0.085, 0.07, 30), closed=True, fill="ink", color=None)
    c.path(oval(q[0] + 0.12, q[1] - 0.05, 0.065, 0.055, 30), closed=True, fill="ink", color=None)
    c.spline([q + (-0.24, 0.10), q + (-0.17, 0.20), q + (-0.06, 0.25)], color="white", width=1.6)
    for r0, m, e in (((4.06, 1.12), (3.70, 1.24), (3.52, 1.56)), ((4.10, 1.26), (3.76, 1.40), (3.66, 1.50))):
        c.path(band([r0, m, e], 0.16), closed=True, fill=tint("membrane", 0.54), color="ink", width=0.9)
    c.spline([(3.96, 1.72), (4.30, 1.76), (4.72, 1.56), (4.76, 1.12), (4.40, 0.94), (4.02, 1.02), (3.86, 1.30)], closed=True, fill=SKIN, color="ink", width=1.0)
    c.path(band([(4.36, 1.60), (4.00, 1.70), (3.72, 1.72), (3.50, 1.72)], 0.17), closed=True, fill=SKIN, color="ink", width=1.0)
    c.path(oval(4.30, 1.50, 0.20, 0.20, 40), closed=True, fill=SKIN, color=None)
    c.path([(4.58, 1.72), (W, 1.92), (W, 0.92), (4.62, 0.90)], closed=True, fill="white", color="ink", width=1.0)
    c.path([(4.70, 1.74), (4.74, 0.90)], color="ink", width=0.6)
