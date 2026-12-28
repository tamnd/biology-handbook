"""F12, Chapter 6, fig:f12-06-threads (03-threads-and-mushrooms.md). One body of threads below a lawn, with three mushrooms and its food."""

import numpy as np

from _f12_06 import BROWN, DARK, SOIL, THREAD, TOPSOIL, crumbs, grass, lead, leaf, mushroom, rect, say, threads, tint, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
G = 1.92


@figure("f12-06-threads", size=(W, H), aspect="equal",
        alt="A cut through a lawn. Above the ground stand three brown mushrooms, and fine spores fall from the largest cap. Below the ground a wide net of white threads joins all three and reaches into a dead root and a buried leaf.")
def draw(c):
    c.view(0, W, 0, H)
    rect(c, 0, 0.02, W, G, TOPSOIL)
    crumbs(c, 0.05, W - 0.05, 0.08, G - 0.06, 90, 12, keep=lambda x, y: y > 0.42)
    # the food: a dead root and a leaf
    p = np.array(sh.spline([(4.05, 0.42), (4.45, 0.62), (4.80, 0.58), (5.27, 0.78)], 12))
    c.polygon(sh.tube(p, np.linspace(0.20, 0.36, len(p))), fill=tint(DARK, 0.20), color="ink", width=1.0)
    for v in (-0.05, 0.05):
        c.path(p[4:-2] + [0, v], color=DARK, width=0.6)
    leaf(c, (0.95, 0.60), 170, 0.66, fill=BROWN, state="holed", ground=TOPSOIL)
    # the net: from each mushroom, and between them
    for x, y in ((1.40, G), (2.62, G), (3.62, G)):
        for a, k in ((270, 1), (232, 2), (308, 3), (205, 4), (335, 5)):
            threads(c, (x, y - 0.03), a, 0.30, f"{x}-{k}", depth=4, color=THREAD, width=1.3, floor=0.55, ceil=G - 0.06, x0=0.30, x1=5.10, spread=30)
    for pts in (((1.40, 1.86), (1.75, 1.52), (2.25, 1.55), (2.62, 1.86)), ((2.62, 1.86), (2.95, 1.45), (3.35, 1.50), (3.62, 1.86)), ((1.40, 1.86), (1.10, 1.35), (0.80, 1.00), (0.62, 0.62)),
                ((3.62, 1.86), (3.95, 1.30), (4.15, 0.90), (4.35, 0.60)), ((2.0, 1.52), (2.6, 1.15), (3.5, 1.05), (4.15, 0.90))):
        c.spline(list(pts), color=THREAD, width=1.7)
    grass(c, 0.02, W, G, 14)
    mushroom(c, 1.40, G - 0.02, 0.62)
    mushroom(c, 2.62, G - 0.02, 0.92)
    mushroom(c, 3.62, G - 0.02, 0.50)
    rs = sh.rng("spores", 1)
    for _ in range(46):
        x = 2.62 + rs.choice([-1, 1]) * rs.uniform(0.13, 0.34)
        c.circle((x, G + rs.uniform(0.14, 0.44)), 0.011, fill=DARK, color=None, n=8)
    say(c, 3.32, 2.98, "mushroom", pos="right", gap=0)
    lead(c, (2.98, 2.66), (3.29, 2.94))
    say(c, 2.12, 2.80, "spores", pos="left", gap=0)
    lead(c, (1.92, 2.70), (2.24, 2.32))
    say(c, 2.30, 0.28, "threads: the body of the fungus")
    say(c, 4.72, 0.24, "dead root")
    say(c, 0.62, 0.24, "old leaf")
