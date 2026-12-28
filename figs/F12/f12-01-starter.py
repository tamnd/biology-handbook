"""F12, Chapter 1, fig:f12-01-starter (03-a-shared-home.md). Who lives in a jar of sourdough, and one day of feeding."""

import numpy as np

from _f12_01 import CRUMB, jar, oval, rod, say, spoon, view, w, yeast
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
RODS = 20


def paste(c, x, y, wide, high, level):
    jar(c, x, y, wide, high, level, CRUMB)
    for u, v, r in ((-0.28, 0.12, 0.05), (0.20, 0.16, 0.07), (-0.05, 0.30, 0.06), (0.30, 0.40, 0.045), (-0.25, 0.46, 0.065), (0.08, 0.52, 0.05)):
        if v < level - 0.06:
            c.polygon(oval(x + u * wide, y + v * high, r * wide), fill="white", color="ink", width=0.6)


@figure("f12-01-starter", size=(W, H), aspect="equal",
        alt="Two panels. Panel a: a jar with paste and bubbles, and beside it a round view with two large yeast cells and twenty small rods, the bacteria. Panel b: five "
            "spoons of old paste in a row; one is kept and four are taken away; four spoons of fresh flour and water are added; after a night the jar is full again. "
            "An arrow leads back to the start.")
def starter(c):
    c.view(0, W, 0, H)
    say(c, 0.0, H - 0.12, "(a)~who lives in the jar", pos="right")
    paste(c, 0.36, 1.10, 0.56, 0.84, 0.64)
    vx, vy, r = 1.42, 1.50, 0.62
    view(c, vx, vy, r)
    big = [(vx - 0.20, vy + 0.17, 0.155, 60), (vx + 0.20, vy - 0.20, 0.155, 20)]
    for x, y, a, d in big:
        yeast(c, x, y, a, angle=d)
    taken = [(x, y, 0.25) for x, y, a, d in big] + [(x + 1.28 * a * np.cos(np.radians(d)), y + 1.2 * a * np.sin(np.radians(d)), 0.14) for x, y, a, d in big]
    rs, n = sh.rng("rods"), 0
    while n < RODS:
        u, v = rs.uniform(-r, r, 2)
        if np.hypot(u, v) > r - 0.09 or any(np.hypot(vx + u - p, vy + v - q) < d for p, q, d in taken):
            continue
        rod(c, vx + u, vy + v, 0.10, rs.uniform(0, 180))
        taken.append((vx + u, vy + v, 0.115))
        n += 1
    c.path([(0.66, 1.62), (vx - r * 0.97, 1.72)], color="muted", width=0.6)
    c.path([(0.66, 1.54), (vx - r * 0.96, 1.33)], color="muted", width=0.6)
    yeast(c, 0.30, 0.62, 0.11)
    say(c, 0.50, 0.62, "yeast: most of the gas", pos="right")
    rod(c, 0.30, 0.32, 0.14, 25)
    say(c, 0.50, 0.32, "bacteria: the acid", pos="right")

    x0 = 2.45
    say(c, x0, H - 0.12, "(b)~one day of feeding", pos="right")
    xs = [x0 + 0.20 + 0.30 * i for i in range(5)]
    for i, x in enumerate(xs):
        spoon(c, x, 2.25, 0.56, CRUMB if i else "accent!55", "ink" if i == 0 else "muted")
    say(c, x0 + 1.75, 2.36, "old paste:", pos="right")
    say(c, x0 + 1.75, 2.18, "1 spoon stays,", pos="right")
    say(c, x0 + 1.75, 2.00, "4 go", pos="right")
    for i, x in enumerate(xs):
        spoon(c, x, 1.33, 0.56, "white" if i else "accent!55")
    say(c, x0 + 1.75, 1.44, "4 spoons of", pos="right")
    say(c, x0 + 1.75, 1.26, "fresh flour", pos="right")
    say(c, x0 + 1.75, 1.08, "and water", pos="right")
    m = x0 + 0.80
    c.arrow((m, 1.84), (m, 1.58), width=1.6)
    c.arrow((m, 0.92), (m, 0.70), width=1.6)
    paste(c, m, 0.02, 0.44, 0.62, 0.72)
    say(c, m + 0.32, 0.30, "next morning: full again", pos="right")
    c.spline([(m - 0.28, 0.30), (x0 + 0.10, 0.36), (x0 - 0.05, 0.75), (x0 - 0.05, 1.70), (x0 + 0.02, 1.98)], color="accent", width=1.4)
    c.arrow((x0 - 0.02, 1.88), (x0 + 0.06, 2.10), color="accent", width=1.4)
