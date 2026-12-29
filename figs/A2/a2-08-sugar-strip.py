"""A2, Chapter 8, fig:a2-08-sugar-strip (section 3). One vessel at four moments of a breakfast, with the liver, a muscle, the gut and an islet."""

import numpy as np

from _a2_08 import GREY, LIVER, ROSE, SHADE, glucagon, glucose, insulin, muscle, organ, say, vessel, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 3.58
VY = 0.72
SUGAR = {4: (0.35, 0.95, 1.62, 2.25), 11: tuple(np.linspace(0.16, 2.46, 11))}


def gut(c, x, y):
    p = sh.spline([(x - 0.24, y + 0.09), (x + 0.17, y + 0.09), (x + 0.22, y + 0.01), (x + 0.12, y - 0.05), (x - 0.12, y - 0.05), (x - 0.22, y - 0.12), (x + 0.22, y - 0.17)], 10)
    c.path(p, color="ink", width=8.4)
    c.path(p, color=SHADE, width=6.6)


def islet(c, x, y, r=0.19):
    for a0, fill in ((90, ROSE), (-90, GREY)):
        a = np.radians(np.linspace(a0, a0 + 180, 25))
        c.polygon(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), fill=fill, color="ink", width=0.9)


def scene(c, many, beta, alpha):
    """The organs, `many` hexagons in the vessel, and the hormones that leave the two halves of the islet."""
    c.view(0, 2.62, 0, 1.45)
    vessel(c, [(0.04, VY), (2.58, VY)], 0.23)
    organ(c, LIVER, 0.52, 1.18, 0.72, fill=ROSE)
    muscle(c, 1.98, 1.15, 0.78)
    gut(c, 0.36, 0.20)
    islet(c, 1.72, 0.21)
    for k, x in enumerate(SUGAR[many]):
        glucose(c, x, VY + (0.045 if k % 2 else -0.045), 0.046)
    for x, y in (*((1.655 - 0.115 * k, 0.51) for k in range(4)), (1.31, VY - 0.05), (0.85, VY - 0.05), (2.0, VY + 0.05), (2.23, VY - 0.05)):
        if beta:
            insulin(c, x, y, 0.032)
            beta -= 1
    for k in range(alpha):
        glucagon(c, 1.80 + 0.125 * k, 0.507, 0.045)


def way(c, a, b):
    c.arrow(a, b, color="ink", width=2.0)


@figure("a2-08-sugar-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. In each, a vessel runs from left to right with small hexagons for glucose. The liver lies above on the left, a muscle above on the right, "
            "the gut below on the left and an islet below on the right, with a light half for beta cells and a dark half for alpha cells. Panel a: few hexagons, an arrow "
            "from the liver to the vessel, triangles from the alpha half. Panel b: many hexagons from the gut, many round dots from the beta half. Panel c: arrows from "
            "the vessel into the liver and into the muscle. Panel d: few hexagons again, triangles from the alpha half, and the arrow leads out of the liver.")
def strip(a, b, d, e):
    scene(a, 4, 1, 3)
    way(a, (0.62, 1.07), (0.62, VY + 0.13))
    say(a, 0.98, 1.16, "liver", pos="right")
    say(a, 1.98, 1.37, "muscle")
    say(a, 0.68, 0.18, "gut", pos="right")
    say(a, 1.49, 0.20, "beta", pos="left")
    say(a, 1.95, 0.20, "alpha", pos="right")
    a.caption = "before the meal"
    scene(b, 11, 4, 1)
    way(b, (0.36, 0.37), (0.36, VY - 0.13))
    b.caption = "sugar comes in"
    scene(d, 11, 8, 1)
    way(d, (0.62, VY + 0.13), (0.62, 1.07))
    way(d, (1.98, VY + 0.13), (1.98, 1.03))
    d.caption = "the answer"
    scene(e, 4, 1, 3)
    way(e, (0.62, 1.07), (0.62, VY + 0.13))
    e.caption = "hours later"
