"""P1, Chapter 11, fig:p1-11-beal-plot (section 5). The bottle of Beal, and how many of 50 seeds of the moth mullein still germinated
(Darlington and Steinbauer 1961; Kivilaan and Bandurski 1973 and 1981; Telewski and Zeevaart 2002; Fleming and others 2023)."""

import numpy as np

from _p1_11 import COAT, SOIL, STORE, lead, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
DATA = [(80, 70), (90, 20), (100, 42), (120, 46), (141, 38)]


@figure("p1-11-beal-plot", size=(W, H), aspect="equal",
        alt="On the left a cut through the soil: a bottle lies aslant with its open mouth down, filled with sand and seeds. On the right a graph with the years in the soil from 60 to 160 across "
            "and the germinated seeds of the moth mullein in percent upwards. Five points: 80 years 70, 90 years 20, 100 years 42, 120 years 46, 141 years 38.")
def beal(c):
    c.view(0, W, 0, H)
    # the bottle in the ground
    c.polygon([(0.02, 0.36), (1.62, 0.36), (1.62, 2.20), (0.02, 2.20)], fill=SOIL, color=None)
    c.path([(0.02, 2.20), (1.62, 2.20)], color="ink", width=1.1)
    for x, l in ((0.16, 0.05), (0.30, -0.05), (0.52, 0.04), (0.98, -0.04), (1.24, 0.06), (1.44, -0.03)):
        c.spline([(x, 2.20), (x + l * 0.4, 2.31), (x + l, 2.42)], color="plastid", width=1.3)
    q = lambda v: sh.place(np.asarray(v, float), (0.82, 1.26), 62, 1.0)
    glass = [(-0.62, -0.10), (-0.40, -0.10), (-0.28, -0.24), (0.50, -0.24), (0.56, -0.16), (0.56, 0.16), (0.50, 0.24), (-0.28, 0.24), (-0.40, 0.10), (-0.62, 0.10)]
    c.polygon(q([(-0.60, -0.085), (-0.39, -0.085), (-0.27, -0.215), (0.49, -0.215), (0.53, -0.15), (0.53, 0.15), (0.49, 0.215), (-0.27, 0.215), (-0.39, 0.085), (-0.60, 0.085)]), fill=STORE, color=None)
    c.path(q(glass), color="ink", width=1.6)
    rs = sh.rng("p1-11", "beal")
    for _ in range(46):
        u, v = rs.uniform(-0.22, 0.47), rs.uniform(-0.17, 0.17)
        c.polygon(q(sh.blob(0.026, 0.018, 0.1, rs=rs, n=10) + [u, v]), fill=COAT, color="ink", width=0.5)
    say(c, 0.82, 0.17, "open mouth, down")
    lead(c, (0.56, 0.28), (0.55, 0.62))
    # the graph
    x0, x1, y0, y1 = 2.32, W - 0.16, 0.56, 2.14
    X = lambda t: x0 + (t - 60) / 100 * (x1 - x0)
    Y = lambda p: y0 + p / 80 * (y1 - y0)
    for p in range(0, 81, 20):
        c.path([(x0, Y(p)), (x1, Y(p))], color="light", width=0.6)
        say(c, x0 - 0.06, Y(p), f"{p}", pos="left")
    for t in range(60, 161, 20):
        c.path([(X(t), y0), (X(t), y0 - 0.05)], color="ink", width=0.8)
        say(c, X(t), y0 - 0.17, f"{t}")
    c.path([(x0, y1 + 0.05), (x0, y0), (x1, y0)], color="ink", width=0.9)
    for t, p in DATA:
        c.point((X(t), Y(p)), color="series1", r=2.8)
        say(c, X(t) + (0.17 if p == 70 else 0), Y(p) + (0 if p == 70 else 0.15), f"{p}")
    say(c, (x0 + x1) / 2, 0.13, "years in the soil")
    say(c, x0 - 0.28, 2.42, r"moth mullein, germinated (\%)", pos="right")
