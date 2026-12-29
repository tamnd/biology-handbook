"""L1, Chapter 4, fig:l1-04-three-circles (05-a-pine-far-from-home.md). Where a species is found, after Soberon and Peterson
(refs/soberon2005.yaml, their Figure 1), with the place of Chile for the radiata pine before people brought its seeds."""

import math

from _l1_04 import CODE, pine, w, words  # noqa: F401
from bhb.figlib import figure, tint

R = 2.1
MID = [(-1.25, 0.75), (1.25, 0.75), (0.0, -1.35)]


def core():
    """The outline of the part where the three circles overlap."""
    pts = []
    for k in range(361):
        a = math.radians(k)
        lo, hi = 0.0, 4.0
        o = (0.0, 0.05)
        for _ in range(40):
            m = (lo + hi) / 2
            p = (o[0] + m * math.cos(a), o[1] + m * math.sin(a))
            if all(math.dist(p, q) <= R for q in MID):
                lo = m
            else:
                hi = m
        pts.append((o[0] + lo * math.cos(a), o[1] + lo * math.sin(a)))
    return pts


@figure("l1-04-three-circles", size=(w(0.85), 3.2), aspect="equal",
        alt="Three overlapping circles. The first is labelled conditions suit it, the second the others let it live, and"
            " the third it has arrived. The part where all three overlap is shaded and labelled the species lives here. A"
            " tree with the word Chile stands in the overlap of the first two circles, outside the third.")
def three_circles(c):
    c.view(-4.9, 5.2, -3.55, 3.2)
    c.polygon(core(), fill=tint("accent", 0.55), color=None)
    for m in MID:
        c.circle(m, R, color="ink", width=1.2)
    pine(c, 0.0, 1.3, 0.36, width=0.6)
    words(c, 0.0, 1.08, "Chile")
    words(c, -2.1, 1.0, "conditions", "suit it", step=0.42)
    words(c, 2.15, 1.0, "the others", "let it live", step=0.42)
    words(c, 0.0, -2.35, "it has arrived")
    c.segment((0.25, -0.2), (3.05, -1.65), color="ink", width=0.7)
    words(c, 3.1, -1.75, "the species", "lives here", step=0.42, pos="right")
