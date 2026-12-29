"""A2, Chapter 1, fig:a2-01-directions (Section 2). The words of direction on a body that stands and on a body that lies."""

import numpy as np

from _a2_01 import head, say, w
from _a2_body import TONE, Body, outlines
from bhb.figlib import figure

W, H = w(1), 3.6
S = 2.72 / 1719


def both(c, p, q):
    c.path([p, q], color="accent", width=1.6, arrow="<->")


@figure("a2-01-directions", size=(W, H), aspect="equal", alt="A body in the anatomical position from the front and from the left side. Double arrows show superior and inferior along the height, medial and lateral from the middle line to the side, proximal and distal along the arm, and anterior and posterior in the side view. A third body lies on its back, and its superior end is still the head.")
def directions(c):
    c.view(0, W, 0, H)
    y = 0.42
    m = 1.42
    b = Body(c, at=(m, y), s=S)
    b.draw("surface/skin", fill=TONE["skin"], width=0.9)
    c.path([(m, y - 0.08), (m, y + 2.80)], color="muted", width=0.7, dash="dashed")
    head(c, m, H - 0.12, "from the front")
    both(c, (0.38, y + 0.10), (0.38, y + 2.62))
    say(c, 0.38, y + 2.76, "superior")
    say(c, 0.38, y - 0.06, "inferior")
    both(c, (m + 0.04, y - 0.12), (m + 0.62, y - 0.12))
    say(c, m - 0.02, y - 0.12, "medial", pos="left")
    say(c, m + 0.66, y - 0.12, "lateral", pos="right")
    both(c, b.p(265, 1420), b.p(385, 830))
    say(c, b.p(235, 1505)[0], b.p(0, 1490)[1], "proximal", pos="right")
    say(c, b.p(385, 0)[0], b.p(0, 760)[1], "distal", pos="right")
    x = 3.30
    d = Body(c, view="side", at=(x, y), s=S, about=(-20, 0))
    d.draw("surface/skin", fill=TONE["skin"], width=0.9)
    head(c, x, H - 0.12, "from the left")
    both(c, (x - 0.25, y - 0.12), (x + 0.25, y - 0.12))
    say(c, x - 0.28, y - 0.30, "anterior")
    say(c, x + 0.36, y - 0.30, "posterior")
    k = 1.28 / 1719
    x0, y0 = 3.96, 1.62
    ring = outlines("surface/skin", "side")[0][0]
    lying = np.stack([x0 + k * (1719 - ring[:, 1]), y0 - k * ring[:, 0]], axis=1)
    c.shapes([lying], color="ink", width=0.9, fill=TONE["skin"])
    c.path([(x0 - 0.02, y0 - 0.12), (x0 + 1.30, y0 - 0.12)], color="ink", width=1.4)
    head(c, x0 + 0.64, 2.42, "lying down")
    both(c, (x0 + 0.03, y0 + 0.32), (x0 + 1.25, y0 + 0.32))
    say(c, x0 - 0.03, y0 + 0.50, "superior", pos="right")
    say(c, x0 + 1.31, y0 + 0.50, "inferior", pos="left")
