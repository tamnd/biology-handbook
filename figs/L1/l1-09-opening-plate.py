"""L1, Chapter 9, fig:l1-09-opening-plate (index.md). A branch with bitten leaves, a caterpillar, a mantis and a bird."""

import numpy as np

from _l1_09 import CODE, HUNTER, at, bird, caterpillar, lead, leaf, mantis, sh, sign, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.02


@figure("l1-09-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a leafy branch. One leaf has three round holes, and a second has a wide bite out of its edge, where a striped caterpillar sits. On the branch above it a green mantis stands"
            " still with folded front legs. At the upper right a small bird sits on a twig and looks down. Small circles mark the parts: P at a leaf, H at the caterpillar, C at the mantis and C at"
            " the bird.")
def plate(c):
    c.view(0, W, 0.28, 0.28 + H)
    branch = sh.spline(np.array([(-0.1, 1.58), (0.9, 1.74), (2.0, 1.84), (3.1, 1.90), (4.2, 2.02), (5.4, 2.30)]), n=10)
    for x, y, s, a, wide in ((0.55, 1.72, 0.85, 98, 1.0), (1.15, 1.80, 0.80, 62, 1.1), (4.75, 2.10, 0.95, -62, 1.0), (4.05, 1.98, 0.70, -78, 1.0), (3.55, 1.97, 0.55, 40, 1.0)):
        leaf(c, x, y, s, a, wide)
    leaf(c, 0.78, 1.66, 1.45, -58, 1.15, holes=((0.34, 0.10, 0.052), (0.52, -0.10, 0.065), (0.66, 0.07, 0.045)))
    leaf(c, 2.05, 1.76, 1.75, -40, 1.15, bite=(0.60, 1, 0.20))
    twig = sh.spline(np.array([(3.62, 1.95), (4.0, 2.27), (4.42, 2.42), (4.86, 2.45)]), n=8)
    c.polygon(sh.tube(twig, np.linspace(0.07, 0.045, len(twig))), fill=HUNTER, color="ink", width=0.8)
    c.polygon(sh.tube(branch, np.linspace(0.13, 0.09, len(branch))), fill=HUNTER, color="ink", width=0.8)
    edge = at([(0.38, 0.09), (0.46, 0.02), (0.58, -0.01), (0.70, 0.0), (0.80, 0.05)], 2.05, 1.76, 1.75, -40)
    caterpillar(c, edge[::-1], 0.155, stripes=8)
    mantis(c, 2.05, 1.885, 1.22)
    bird(c, 4.56, 2.44, 1.02, mirror=True, angle=16)
    sign(c, 0.35, 0.75, "P")
    lead(c, (0.45, 0.78), (0.90, 0.92))
    sign(c, 3.55, 1.25, "H")
    lead(c, (3.45, 1.23), (3.22, 1.12))
    sign(c, 1.62, 2.86, "C")
    lead(c, (1.72, 2.83), (2.24, 2.68))
    sign(c, 3.48, 2.96, "C")
    lead(c, (3.58, 2.94), (3.94, 2.86))
