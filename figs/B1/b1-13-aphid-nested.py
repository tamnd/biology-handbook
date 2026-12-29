"""B1, Chapter 13, fig:b1-13-aphid-nested (section 5). From the aphid to its large cells and to one Buchnera."""

import math

import numpy as np

from _b1_13 import FAINT, PALE, SHADE, aphid, head, lead, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
CELL, CR = (2.75, 1.30), 0.70
ONE, OR = (4.52, 1.30), 0.60


@figure("b1-13-aphid-nested", size=(W, H), aspect="equal",
        alt="Three drawings joined by thin lines that show an enlargement. Left: an aphid on a stem, with its beak in the stem and two groups of round cells in its "
            "body. Middle: one of these cells, with a nucleus in the centre and many round bacteria around it. Right: one bacterium with its two membranes and a "
            "third membrane around it that belongs to the aphid.")
def nested(c):
    c.view(0, W, 0, H)
    head(c, 0.92, H - 0.12, "Aphid")
    head(c, CELL[0], H - 0.12, "One large cell")
    head(c, ONE[0], H - 0.12, "One bacterium")
    x, y, s = 0.92, 1.36, 1.55
    foot = y - 0.27 * s
    c.polygon([(0.03, foot - 0.20), (1.75, foot - 0.20), (1.75, foot), (0.03, foot)], fill=PALE, color=None)
    for v in (0, -0.20):
        c.path([(0.03, foot + v), (1.75, foot + v)], color="ink", width=0.9)
    c.path([(0.03, foot - 0.09), (1.75, foot - 0.09)], color=tint("ink", 0.45), width=2.0)
    c.path([(x - 0.26 * s, foot), (x - 0.245 * s, foot - 0.09)], color="ink", width=1.0)
    aphid(c, x, y, s, fill=SHADE)
    spots = [(-0.10, 0.045), (-0.045, 0.00), (-0.10, -0.045), (-0.035, 0.08), (0.14, 0.09), (0.21, 0.06), (0.15, 0.01), (0.22, -0.02), (0.14, -0.065)]
    for u, v in spots:
        c.circle((x + u * s, y + v * s), 0.034 * s, fill="accent", color="white", width=0.5)
    p = (x + 0.21 * s, y + 0.06 * s)
    for m in (1, -1):
        c.segment((p[0], p[1] + m * 0.05), (CELL[0] - 0.30, CELL[1] + m * 0.635), color="ink", width=0.5)
    # the large cell
    c.circle(CELL, CR, fill=FAINT, color="ink", width=1.1)
    c.circle(CELL, 0.21, fill="white", color="ink", width=0.9)
    for r, n, ph in ((0.35, 8, 10), (0.55, 13, 0)):
        for k in range(n):
            a = math.radians(ph + 360 * k / n)
            c.circle((CELL[0] + r * math.cos(a), CELL[1] + r * math.sin(a)), 0.088, fill="accent", color="white", width=0.6)
    q = (CELL[0] + 0.55, CELL[1])
    for m in (1, -1):
        c.segment((q[0] + 0.02, q[1] + m * 0.088), (ONE[0] - 0.24, ONE[1] + m * 0.55), color="ink", width=0.5)
    # one bacterium
    c.circle(ONE, OR, fill="white", color="ink", width=1.4)
    c.circle(ONE, OR - 0.10, fill="white", color="accent", width=1.6)
    c.circle(ONE, OR - 0.17, fill=SHADE, color="accent", width=1.6)
    rs = sh.rng("b1-13", "loop")
    t = np.linspace(0, 2 * math.pi, 26)[:-1]
    loop = np.stack([ONE[0] + 0.24 * np.cos(t) * (1 + rs.uniform(-0.45, 0.25, 25)), ONE[1] + 0.24 * np.sin(t) * (1 + rs.uniform(-0.45, 0.25, 25))], axis=1)
    c.polygon(sh.spline(loop, 6, closed=True), fill=None, color="ink", width=0.9)
    say(c, CELL[0], 0.32, "nucleus in the middle")
    say(c, 5.24, 0.42, r"membrane of the aphid", pos="left")
    lead(c, (4.80, 0.52), (4.80, 0.775))
    say(c, 5.24, 0.14, r"two membranes of its own", pos="left")
    lead(c, (3.62, 0.24), (3.62, 0.62), (4.18, 0.955))
    assert oval
