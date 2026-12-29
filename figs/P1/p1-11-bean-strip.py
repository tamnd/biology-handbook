"""P1, Chapter 11, fig:p1-11-bean-strip (section 3). A bean from the dry seed to the first leaf with three leaflets."""

import numpy as np

from _p1_11 import COAT, SOIL, STEM, STORE, bean, bean_line, blade, line, put, rod, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 6
W, H = w(1), 3.58
VW, VH = 1.70, 1.42
G = 0.62


def seed_leaf(c, x, y, s, angle, flip=False, shrunk=False):
    p = bean_line() * ([1, 0.62] if shrunk else [1, 1])
    c.polygon(put(x, y, s, angle, flip)(p), fill=COAT if shrunk else STORE, color="ink", width=0.8)


def roots(c, x, y, low, n):
    line(c, (x, y), (x + 0.01, (y + low) / 2), (x, low), width=1.8)
    for k in range(n):
        t = y - (y - low) * (0.22 + 0.60 * k / max(n - 1, 1))
        for m in (1, -1):
            line(c, (x, t), (x + m * 0.14, t - 0.05), (x + m * (0.30 - 0.03 * k), t - 0.11), width=0.8)


@figure("p1-11-bean-strip", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="A strip of six panels, each with the soil cut open. Panel a: a dry bean lies in the soil. Panel b: the bean is larger and its coat is wrinkled. Panel c: a root has come out at the hollow side "
            "of the bean and bends down. Panel d: a stem bent like a hook has pulled the two seed leaves up to the surface, and the root has branches. Panel e: the stem stands upright with "
            "two simple leaves opposite each other, and the two seed leaves below them are smaller. Panel f: the plant is taller, the seed leaves have fallen, and above the two simple leaves stands "
            "a leaf made of three leaflets.")
def strip(*P):
    for k, c in enumerate(P):
        g = 1.16 if k < 3 else G
        c.view(0, VW, 0, VH)
        c.polygon([(0, 0), (VW, 0), (VW, g), (0, g)], fill=SOIL, color=None)
        c.path([(0, g), (VW, g)], color="ink", width=0.9)
    a, b, c, d, e, f = P
    x = 0.85
    bean(a, x, 0.58, 0.56)
    a.caption = "day 0, dry"
    bean(b, x, 0.58, 0.76, width=1.0)
    q = put(x, 0.58, 0.76)
    for u in (-0.32, -0.16, 0.0, 0.16, 0.32):
        b.spline(q([(u, 0.27 - abs(u) * 0.2), (u + 0.04, 0.17), (u - 0.01, 0.06)]), color="ink", width=0.7)
    for m in (1, -1):
        for y in (0.34, 0.86):
            b.arrow((x + m * 0.74, y), (x + m * 0.44, 0.58 + (y - 0.58) * 0.45), color="water", width=1.0)
    b.caption = "first day, water goes in"
    line(c, (x + 0.06, 0.62), (x + 0.20, 0.46), (x + 0.21, 0.12), width=6.4)
    line(c, (x + 0.06, 0.62), (x + 0.20, 0.46), (x + 0.21, 0.13), width=4.6, color=STEM)
    bean(c, x - 0.04, 0.74, 0.76, hilum=False)
    c.caption = "the root comes out"
    # the hook
    roots(d, x, 0.46, 0.04, 3)
    p = rod(d, [(x, 0.42), (x, 0.72), (x + 0.02, 0.92), (x + 0.12, 1.00), (x + 0.21, 0.91), (x + 0.22, 0.80)], 0.085)
    seed_leaf(d, x + 0.18, 0.66, 0.40, -72)
    seed_leaf(d, x + 0.28, 0.68, 0.40, -100, flip=True)
    d.caption = "day 8 to 10"
    # two simple leaves, opposite
    roots(e, x, 0.60, 0.04, 4)
    rod(e, [(x, 0.60), (x, 0.90), (x, 1.12)], 0.07)
    for m in (1, -1):
        seed_leaf(e, x + m * 0.13, 0.86, 0.26, m * 48, flip=m < 0, shrunk=True)
        blade(e, (x + m * 0.02, 1.10), 90 - m * 72, 0.42, 0.30, veins=2, stalk=0.12)
    blade(e, (x, 1.12), 90, 0.13, 0.05, veins=0)
    e.caption = "day 11 to 15"
    # the first leaf of three leaflets
    roots(f, x, 0.60, 0.03, 4)
    rod(f, [(x, 0.60), (x, 0.90), (x, 1.20)], 0.07)
    for m in (1, -1):
        f.path([(x + m * 0.03, 0.74), (x + m * 0.06, 0.74)], color="ink", width=1.6)
        blade(f, (x + m * 0.02, 0.86), 90 - m * 95, 0.40, 0.26, veins=2, stalk=0.12)
    v = np.array([x + 0.30, 1.16])
    f.path([(x, 1.04), v], color="ink", width=1.3)
    for g in (122, 30, -38):
        blade(f, v, g, 0.25, 0.16, veins=1, stalk=0.04)
    blade(f, (x - 0.01, 1.19), 108, 0.16, 0.06, veins=0)
    f.caption = "day 16 to 21"
