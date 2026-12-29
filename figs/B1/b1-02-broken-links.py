"""B1, Chapter 2, fig:b1-02-broken-links (section 5). Three ways in which the chain breaks."""

import numpy as np

from _b1_02 import BROTH, FAINT, GREY, PALE, dish, head, heap, rod, say, w
from bhb.figlib import MAIN, figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.80


def body(c, x, y, s, flat=False, dots=False, seed=1):
    """A person of the height s; flat: lying with the head at the left."""
    q = lambda p: sh.place(p, (x, y), 90 if flat else 0, s)      # noqa: E731
    p = sh.union([sh.capsule(0.46, 0.25) @ np.array([[0, 1], [-1, 0]]) + (0, 0.55),
                  *[sh.capsule(0.46, 0.10) @ np.array([[0, 1], [-1, 0]]) + (0.065 * m, 0.24) for m in (1, -1)],
                  *[sh.place(sh.capsule(0.36, 0.075), ((0.135 if flat else 0.16) * m, 0.56), 90 + (3 if flat else 12) * m) for m in (1, -1)]], 0.008, blend=1.5, n=80)
    c.polygon(q(p), fill=PALE, color="ink", width=0.8)
    c.polygon(q(sh.blob(0.105, 0.12, rough=0) + (0, 0.90)), fill=PALE, color="ink", width=0.8)
    if dots:
        for a, b in ((-0.05, 0.70), (0.05, 0.63), (-0.045, 0.55), (0.055, 0.49), (-0.02, 0.43)):
            m = q([(a, b)])[0]
            c.circle(m, 0.026, fill="accent", color=None)


@figure("b1-02-broken-links", size=(W, H), aspect="equal",
        alt="Three panels. Left, link 1: five people, of whom two are ill and lie down and one who stands and is well has the same dots in the body as the "
            "ill ones. Middle, link 2: a round dish without any colony, and beside it a large host cell with many small rods inside. Right, link 2 for a virus: a "
            "filter wall with narrow pores between two jars; large rods stay above, thin short rods go through.")
def links(c):
    c.view(0, W, 0, H)
    x1, x2 = 1.80, 3.62
    for x in (x1, x2):
        c.path([(x, 0.10), (x, H - 0.08)], color="light", width=0.8)
    # link 1
    m = x1 / 2 - 0.03
    head(c, m, H - 0.14, "link 1")
    for k, x in enumerate((0.36, 0.87, 1.38)):
        body(c, x, 1.56, 0.86, dots=k == 1)
    for y in (1.03, 0.54):
        c.path([(0.22, y - 0.02), (1.52, y - 0.02)], color="ink", width=1.6)
        c.path([(0.22, y - 0.10), (0.22, y + 0.20)], color="ink", width=1.6)
        c.path([(1.52, y - 0.10), (1.52, y + 0.06)], color="ink", width=1.6)
        body(c, 1.38, y + 0.165, 1.00, flat=True, dots=True)
    say(c, m, 0.22, "one is well")
    # link 2
    m = (x1 + x2) / 2
    head(c, m, H - 0.14, "link 2")
    dish(c, m, 2.00, 0.40)
    cell = sh.blob(0.66, 0.43, rough=0.06, rs=sh.rng("host", 2), n=70)
    c.polygon(cell + (m, 1.00), fill=FAINT, color="ink", width=1.0)
    c.polygon(sh.blob(0.20, 0.17, rough=0) + (m + 0.22, 1.04), fill=GREY, color="ink", width=0.7)
    for p, t in heap(60, 0.62, 0.13, 0.045, 7, tilt=20, gap=1.7):
        q = p * (1, 0.66)
        if np.hypot((q[0] - 0.22) / 0.30, (q[1] - 0.04) / 0.27) > 1 and np.hypot(q[0] / 0.49, q[1] / 0.32) < 1:
            rod(c, m + q[0], 1.00 + q[1], 0.13, 0.045, t)
    say(c, m, 0.22, "only in a cell")
    # link 2, a virus
    m = (x2 + W) / 2 + 0.02
    a, b = m - 0.56, m + 0.56
    head(c, m, H - 0.14, "link 2, a virus")
    c.polygon([(a, 0.52), (b, 0.52), (b, 2.28), (a, 2.28)], fill=BROTH, color=None)
    c.path([(a, 2.42), (a, 0.50), (b, 0.50), (b, 2.42)], color="ink", width=1.1)
    n = 8
    e = np.linspace(a, b, n + 1)
    for k in range(n):
        g0, g1 = (0.0 if k == 0 else 0.018), (0.0 if k == n - 1 else 0.018)
        c.polygon([(e[k] + g0, 1.34), (e[k + 1] - g1, 1.34), (e[k + 1] - g1, 1.58), (e[k] + g0, 1.58)], fill=GREY, color=None)
    for x, y, t in ((-0.32, 1.70, 5), (0.10, 1.69, -4), (0.36, 1.86, 40), (-0.08, 1.93, 15), (-0.34, 2.06, -30), (0.18, 2.12, -10)):
        rod(c, m + x, y, 0.30, 0.105, t)
    rs = sh.rng("virus", 6)
    done = []
    for lo, hi, many in ((1.70, 2.20, 0), (0.60, 1.26, 24)):
        for _ in range(4000):
            if len(done) >= many:
                break
            p = np.array([rs.uniform(a + 0.09, b - 0.09), rs.uniform(lo, hi)])
            if all(np.hypot(*(p - q)) > 0.13 for q in done):
                done.append(p)
                t = rs.uniform(0, 180)
                c.path(sh.place([(-0.045, 0), (0.045, 0)], p, t), color="ink", width=1.4, layer=MAIN)
    for k in (2, 4, 6):
        c.path([(e[k], 1.41), (e[k], 1.51)], color="ink", width=1.4)
    for x, y, t in ((-0.46, 1.90, 70), (0.02, 1.80, 0), (0.46, 1.66, 85), (0.46, 2.14, 20), (-0.10, 2.18, 60), (-0.14, 1.78, 20)):
        c.path(sh.place([(-0.045, 0), (0.045, 0)], (m + x, y), t), color="ink", width=1.4)
    say(c, m, 0.22, "through the filter")
