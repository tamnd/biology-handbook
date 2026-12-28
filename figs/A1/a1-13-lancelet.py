"""A1, Chapter 13, fig:a1-13-lancelet (section 3). A lancelet in the sand and a cut across its throat."""

import numpy as np

from _a1_13 import INNER, MIDDLE, OUTER, PALE, ROD, lancelet, lead, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 2
W, H = w(1), 3.6
SAND = tint("muted", 0.72)


def side(c):
    ground = 0.42
    c.polygon([(-2.6, -0.92), (2.6, -0.92), (2.6, ground), (-2.6, ground)], fill=SAND, color=None)
    c.segment((-2.6, ground), (2.6, ground), color="ink", width=1.0)
    rs = sh.rng("a1-13", "sand")
    pts = [(rs.uniform(-2.5, 2.5), rs.uniform(ground - 0.10, ground - 0.03)) for _ in range(70)]
    c.stipple(pts, 0.022, color="ink", layer=2)
    q = lancelet(c, 0.05, 0.10, 3.55, angle=-20, slits=11, fill="white")
    at = lambda u, v: np.asarray(q([(u, v)])[0])
    c.arrow(at(-0.60, -0.10), at(-0.50, -0.050), color="series1", width=1.8)
    p = at(0.12, -0.073)
    c.circle(p, 0.035, fill="white", color="ink", width=1.0)
    c.arrow(at(0.12, -0.092), at(0.105, -0.165), color="series1", width=1.8)
    for words, xy, uv, pos in (("feelers", (-2.55, 0.80), (-0.468, -0.045), "right"),
                               ("nerve cord", (-0.30, 0.84), (-0.20, 0.052), "right"),
                               ("rod", (0.62, 0.64), (0.06, 0.020), "right"),
                               ("slits", (-1.75, -0.40), (-0.27, -0.032), "center"),
                               ("pore", (-0.45, -0.72), (0.111, -0.078), "left"),
                               ("gut", (0.55, -0.80), (0.20, -0.028), "center")):
        say(c, *xy, words, pos=pos)
        x, y = xy
        start = {"feelers": (x + 0.66, y - 0.04), "nerve cord": (x + 0.05, y - 0.09), "rod": (x + 0.10, y - 0.09), "slits": (x + 0.10, y + 0.10), "pore": (x + 0.02, y + 0.03), "gut": (x + 0.05, y + 0.10)}[words]
        lead(c, start, at(*uv))


def cut(c):
    k = 1.0
    out = sh.spline([(0.0, 0.80), (0.05, 0.62), (0.20, 0.50), (0.42, 0.20), (0.50, -0.15), (0.44, -0.45), (0.33, -0.66), (0.22, -0.62), (0.0, -0.58), (-0.22, -0.62), (-0.33, -0.66), (-0.44, -0.45), (-0.50, -0.15), (-0.42, 0.20), (-0.20, 0.50), (-0.05, 0.62)], 8, closed=True) * k
    c.polygon(out, fill=PALE, color="ink", width=1.2)
    for m in (1, -1):
        mus = sh.spline([(0.045, 0.50), (0.17, 0.44), (0.37, 0.17), (0.445, -0.15), (0.40, -0.40), (0.355, -0.42), (0.345, -0.15), (0.26, 0.06), (0.15, 0.14), (0.125, 0.26), (0.07, 0.36)], 8, closed=True) * [m, 1]
        c.polygon(mus, fill=MIDDLE, color="ink", width=0.8)
        c.stipple([(m * u, v) for u, v in ((0.12, 0.42), (0.17, 0.33), (0.19, 0.22), (0.25, 0.28), (0.27, 0.16), (0.32, 0.16), (0.33, 0.04), (0.38, 0.05), (0.37, -0.07), (0.42, -0.08), (0.39, -0.18), (0.39, -0.29), (0.42, -0.22), (0.12, 0.35))], 0.022, color="ink", layer=2)
    c.polygon(sh.spline([(0.0, 0.10), (0.18, 0.02), (0.29, -0.16), (0.30, -0.36), (0.20, -0.50), (0.0, -0.53), (-0.20, -0.50), (-0.30, -0.36), (-0.29, -0.16), (-0.18, 0.02)], 8, closed=True), fill="white", color="ink", width=0.8)
    ring = sh.resample(sh.spline([(0.0, 0.08), (0.12, -0.02), (0.18, -0.20), (0.12, -0.38), (0.0, -0.45), (-0.12, -0.38), (-0.18, -0.20), (-0.12, -0.02)], 10, closed=True), n=26)
    for p in ring[:-1]:
        c.polygon(oval(*p, 0.027, 0.020), fill=INNER, color="ink", width=0.6)
    c.circle((0, 0.23), 0.105, fill=ROD, color="ink", width=0.9)
    c.circle((0, 0.42), 0.055, fill=OUTER, color="ink", width=0.7)
    c.circle((0, 0.42), 0.016, fill="white", color=None)
    for words, y, a, side in (("fin edge", 0.66, (0.02, 0.68), 1), ("rod", 0.40, (0.05, 0.25), 1), ("muscle", 0.02, (0.40, -0.02), 1), ("bars of the throat", -0.32, (0.165, -0.28), 1),
                              ("nerve cord", 0.52, (-0.035, 0.43), -1), ("water space", -0.32, (-0.24, -0.30), -1), ("skin", 0.02, (-0.462, 0.02), -1)):
        x = side * 0.92
        say(c, x, y, words, pos="right" if side > 0 else "left")
        lead(c, (x - side * 0.03, y), a)


@figure("a1-13-lancelet", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="Two drawings of a lancelet. Panel a: a side view, half buried in sand, with a ring of feelers round the mouth at the upper left. Inside "
            "run a hollow nerve cord, a rod with cross lines below it, a throat with slanting slits and a gut that opens before the tail. Arrows show "
            "water going in at the mouth and out at a pore on the belly side. Panel b: a cut across the throat. From top to bottom: a fin edge, the "
            "small hollow nerve cord, the round rod, a throat with a wall of bars, and round the throat a white space for water. Thick muscle lies on "
            "both sides.")
def both(a, b):
    a.view(-2.62, 2.62, -0.94, 0.98)
    side(a)
    a.caption = "in the sand, from the side"
    b.view(-2.62, 2.62, -0.70, 0.84)
    cut(b)
    b.caption = "cut across the throat"
