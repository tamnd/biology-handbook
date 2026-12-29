"""P1, Chapter 11, fig:p1-11-opening-plate (index.md). A coconut has come up the beach and grows; another one floats."""

import numpy as np

from _p1_11 import GREY, LEAF, SAND, WATER, coconut, frond, line, oval, rod, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
SEA = 2.02


def young_leaf(c, base, tip, bend, wide, split=0.35):
    """The first leaves of a coconut are whole, with folds along them and a notch at the tip."""
    base, tip = np.asarray(base, float), np.asarray(tip, float)
    mid = (base + tip) / 2 + np.asarray(bend, float)
    p = sh.resample(sh.spline([base, mid, tip], 16), n=50)
    nr = sh.normals(p)
    t = np.linspace(0, 1, 50)
    h = wide / 2 * np.sin(np.pi * (0.06 + 0.80 * t)) ** 0.8
    d = sh.tangents(p)[-1]
    horns = [p[-1] + nr[-1] * h[-1] * 1.0 + d * wide * split, p[-1] - d * wide * 0.25, p[-1] - nr[-1] * h[-1] * 1.0 + d * wide * split]
    c.polygon(np.vstack([p + nr * h[:, None], horns, (p - nr * h[:, None])[::-1]]), fill=LEAF, color="ink", width=1.0)
    for v in (-0.55, 0.0, 0.55):
        c.path(p[4:-3] + nr[4:-3] * h[4:-3, None] * v, color="ink", width=0.5)


@figure("p1-11-opening-plate", size=(W, H), aspect="equal",
        alt="A beach. In front, a coconut in its brown husk lies half in the sand. From its right end rises a green shoot with three whole leaves, and "
            "thin roots go down through the husk into the sand. Behind the beach is the sea, where a second coconut floats among small waves. At the right a "
            "coconut palm leans over the water with two nuts under its crown.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, SEA), (W - 0.02, SEA), (W - 0.02, H - 0.02), (0.02, H - 0.02)], fill=tint("water", 0.93), color=None)
    c.polygon([(0.02, 0.9), (W - 0.02, 0.9), (W - 0.02, SEA), (0.02, SEA)], fill=WATER, color=None)
    c.segment((0.02, SEA), (W - 0.02, SEA), color="water", width=0.9)
    shore = sh.spline([(0.02, 1.16), (1.2, 1.30), (2.6, 1.22), (3.9, 1.34), (W - 0.02, 1.50)], 14)
    c.polygon(np.vstack([shore, [(W - 0.02, 0.02), (0.02, 0.02)]]), fill=SAND, color=None)
    c.path(shore + [0, 0.05], color="white", width=2.6)
    c.path(shore, color="ink", width=0.7)
    for x, y, s in ((0.35, 1.80, 0.30), (1.5, 1.90, 0.26), (3.35, 1.55, 0.32), (0.75, 1.52, 0.30), (3.55, 1.86, 0.24), (2.15, 1.50, 0.28), (4.75, 1.80, 0.28)):
        c.spline([(x, y), (x + s * 0.25, y + 0.035), (x + s * 0.5, y), (x + s * 0.75, y + 0.035), (x + s, y)], color="water", width=0.9)
    # the floating nut, half under water
    coconut(c, 3.10, 1.80, 0.42, 6, width=0.9)
    c.polygon([(2.82, 1.76), (3.38, 1.76), (3.38, 1.60), (2.82, 1.60)], fill=WATER, color=None)
    c.spline([(2.76, 1.76), (2.90, 1.79), (3.04, 1.755), (3.18, 1.79), (3.32, 1.755), (3.46, 1.78)], color="water", width=1.1)
    # the palm
    trunk = sh.resample(sh.spline([(4.86, 1.28), (4.72, 1.75), (4.42, 2.28), (4.02, 2.70)], 16), n=50)
    c.polygon(sh.tube(trunk, np.linspace(0.20, 0.11, 50)), fill=tint("ink", 0.62), color="ink", width=0.9)
    nr = sh.normals(trunk)
    for k in range(4, 48, 3):
        c.path([trunk[k] + nr[k] * 0.07, trunk[k] - nr[k] * 0.07], color="ink", width=0.5)
    c.polygon(oval(4.86, 1.20, 0.26, 0.09), fill=SAND, color=None)
    top = (4.00, 2.74)
    for tip, sag in (((3.02, 2.62), 0.30), ((3.22, 3.12), 0.22), ((3.18, 2.24), 0.34), ((4.72, 3.18), 0.16), ((5.08, 2.72), 0.32), ((3.72, 3.34), 0.06), ((4.36, 3.34), 0.05), ((4.88, 2.32), 0.34)):
        frond(c, top, tip, sag, long=0.20)
    for x, y, a in ((3.93, 2.57, -78), (4.12, 2.55, -96)):
        coconut(c, x, y, 0.21, a, streaks=False, width=0.9)
    # the nut in front, with its roots and its shoot
    rod(c, [(1.74, 0.72), (1.92, 0.92), (1.96, 1.24)], 0.15, fill=tint("plastid", 0.62))
    young_leaf(c, (1.94, 1.16), (1.28, 2.52), (-0.02, 0.10), 0.36)
    young_leaf(c, (1.98, 1.16), (2.52, 2.62), (0.10, 0.04), 0.32)
    young_leaf(c, (1.96, 1.16), (1.92, 2.95), (0.03, 0.0), 0.27, split=0.5)
    coconut(c, 1.22, 0.72, 1.18, -4, width=1.3)
    sand = sh.spline([(0.42, 0.52), (0.75, 0.50), (1.10, 0.44), (1.50, 0.50), (1.82, 0.55), (2.10, 0.50)], 10)
    c.polygon(np.vstack([sand, [(2.10, 0.03), (0.42, 0.03)]]), fill=SAND, color=None)
    c.path(sand, color="ink", width=0.7)
    for pts in (((1.62, 0.50), (1.75, 0.34), (1.72, 0.12)), ((1.52, 0.46), (1.50, 0.28), (1.58, 0.08)), ((1.36, 0.46), (1.28, 0.26), (1.30, 0.08)), ((1.74, 0.54), (1.94, 0.44), (2.02, 0.22))):
        line(c, *pts, color=GREY, width=1.6)
    rs = sh.rng("p1-11", "sand")
    for _ in range(60):
        x, y = rs.uniform(0.1, W - 0.1), rs.uniform(0.08, 1.05)
        if not (0.45 < x < 2.4 and y > 0.05):
            c.point((x, y), color=GREY, r=0.5)
