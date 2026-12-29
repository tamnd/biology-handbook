"""P1, Chapter 1, fig:p1-01-opening-plate (index.md). Duhamel's oak in a vessel of filtered river water (duhamel1758)."""

import numpy as np

from _p1_01 import PALE, WATER, box, head, lead, line, oak_leaf, say, sh, taper, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
TABLE = 0.50
WOOD = tint("membrane", 0.62)
BARK = tint("membrane", 0.25)
CLAY = tint("rna", 0.66)


def jug(c, x, y, s):
    p = sh.spline([(-0.17, 0), (-0.27, 0.22), (-0.22, 0.46), (-0.09, 0.62), (-0.10, 0.74), (0.10, 0.74), (0.09, 0.62), (0.22, 0.46), (0.27, 0.22), (0.17, 0)], 8)
    line(c, (x + 0.09 * s, y + 0.66 * s), (x + 0.32 * s, y + 0.64 * s), (x + 0.33 * s, y + 0.42 * s), (x + 0.23 * s, y + 0.34 * s), width=2.6)
    c.polygon(p * s + np.array([x, y]), fill=CLAY, color="ink", width=1.0)
    c.path(np.array([(-0.245, 0.40), (0, 0.375), (0.245, 0.40)]) * s + np.array([x, y]), color="ink", width=0.5)


@figure("p1-01-opening-plate", size=(W, H), aspect="equal",
        alt="A room with a window. On a table stands a wide glass vessel full of water, with a wooden lid. A young oak with four branches and lobed leaves stands in a "
            "hole of the lid, and its long brown roots hang down in the clear water. Beside it stand two stoneware jugs and a pot with sand, from which water drips "
            "into a bowl.")
def plate(c):
    c.view(0, W, 0, H)
    box(c, 0.02, 0.02, W - 0.02, H - 0.02, fill=tint("muted", 0.93), color=None)
    # the window
    box(c, 0.22, 1.72, 1.42, 3.34, fill=tint("water", 0.90), color="ink", width=1.6)
    c.segment((0.82, 1.72), (0.82, 3.34), color="ink", width=1.2)
    for y in (2.26, 2.80):
        c.segment((0.22, y), (1.42, y), color="ink", width=1.0)
    box(c, 0.12, 1.62, 1.52, 1.72, fill="white", width=0.9)
    # the table
    box(c, 0.02, 0.32, W - 0.02, TABLE, fill=WOOD, width=0.9)
    # sand filter on its stand, and the bowl
    for x in (0.34, 1.16):
        c.segment((x, TABLE), (x, 1.04), color="ink", width=1.6)
    box(c, 0.28, 1.02, 1.22, 1.07, fill=WOOD)
    c.polygon([(0.58, 1.07), (0.50, 1.46), (1.00, 1.46), (0.92, 1.07)], fill=CLAY, color="ink", width=1.0)
    c.polygon([(0.52, 1.38), (0.98, 1.38), (0.99, 1.44), (0.51, 1.44)], fill=tint("membrane", 0.78), color=None)
    for y in (0.97, 0.86):
        c.polygon(sh.blob(0.018, 0.030, 0, n=16) + np.array([0.75, y]), fill="water", color=None)
    c.polygon([(0.48, 0.76), (0.56, TABLE + 0.01), (0.94, TABLE + 0.01), (1.02, 0.76)], fill="white", color="ink", width=1.0)
    c.polygon([(0.505, 0.68), (0.555, TABLE + 0.025), (0.945, TABLE + 0.025), (0.995, 0.68)], fill=tint("water", 0.6), color=None)
    # the vessel
    x0, x1, top = 1.86, 3.34, 1.62
    X = 2.60
    c.polygon([(x0, TABLE + 0.01), (x1, TABLE + 0.01), (x1, top - 0.10), (x0, top - 0.10)], fill=WATER, color=None)
    for dx, z, bend in ((-0.42, 0.70, -0.10), (-0.24, 0.86, 0.05), (-0.08, 0.95, -0.06), (0.10, 0.90, 0.07), (0.28, 0.80, -0.05), (0.46, 0.66, 0.09)):
        taper(c, [(X, top), (X + 0.45 * dx, top - 0.38 * z), (X + 0.8 * dx + bend, top - 0.72 * z), (X + dx, top - z)], 0.050, fill=BARK, tip=0.25)
        for t, m in ((0.40, 1), (0.55, -1), (0.70, 1)):
            a, b = X + dx * t + bend * 0.4, top - z * t
            taper(c, [(a, b), (a + m * 0.10, b - 0.07), (a + m * 0.17, b - 0.18)], 0.020, fill=BARK, tip=0.4)
    c.path([(x0, top), (x0, TABLE + 0.01), (x1, TABLE + 0.01), (x1, top)], color="ink", width=1.6)
    c.segment((x0, top - 0.10), (x1, top - 0.10), color="water", width=1.0)
    c.segment((x0 + 0.08, 0.72), (x0 + 0.08, 1.30), color="white", width=2.0)
    # the oak: 49 cm of stem on the page
    stem = sh.spline([(X, top - 0.02), (X + 0.03, top + 0.50), (X - 0.02, top + 0.95), (X + 0.01, top + 1.32)], 20)
    at = lambda t: stem[int(t * (len(stem) - 1))]
    for t, a, r in ((0.42, 152, 0.60), (0.56, 26, 0.64), (0.72, 142, 0.46), (0.84, 40, 0.42)):
        q = np.radians(a)
        p = at(t)
        e = p + r * np.array([np.cos(q), np.sin(q)])
        m = (p + e) / 2 + np.array([0, -0.03])
        taper(c, [p, m, e], 0.036, fill=BARK, tip=0.5)
        for u, da in ((0.50, 58), (0.68, -52), (0.86, 48), (1.0, 0)):
            oak_leaf(c, *(p + (e - p) * u), 0.31, a + da)
    for da in (-58, 58, 0):
        oak_leaf(c, *at(1.0), 0.32, 90 + da)
    c.polygon(sh.tube(stem, 0.070 * np.linspace(1, 0.5, len(stem))), fill=BARK, color="ink", width=0.6)
    box(c, x0 - 0.09, top, x1 + 0.09, top + 0.10, fill=WOOD, width=1.0)
    # the jugs
    jug(c, 3.94, TABLE + 0.01, 1.16)
    jug(c, 4.76, TABLE + 0.01, 1.16)
    head(c, 3.66, 2.62, "a young oak", pos="right")
    say(c, 3.66, 2.38, "in water, no soil", pos="right")
    say(c, 0.75, 0.16, "sand filter")
    say(c, X, 0.16, "roots in clear water")
    say(c, 4.36, 0.16, "jugs of river water")
