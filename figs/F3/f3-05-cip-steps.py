"""F3, Chapter 5, fig:cip-steps. The rule for R and S. Rank the four groups one to four by the priority rule, turn the
lowest, group four, to the back, then read one, two, three. Clockwise is R and anticlockwise is S."""

import numpy as np

from _f3_05 import hashed, w  # noqa: F401
from bhb.figlib import figure


def curved_arrow(c, centre, r, a0, a1, color="ink"):
    """An arc of radius r from a0 to a1 degrees, drawn with an arrowhead at a1 (clockwise if a1 < a0)."""
    a = np.radians(np.linspace(a0, a1, 40))
    pts = [(centre[0] + r * np.cos(t), centre[1] + r * np.sin(t)) for t in a]
    c.path(pts, color=color, width=1.2, arrow="->")


def tetra(c, ox, order, sense):
    o = (ox, 0.1)
    g1, g2, g3 = (ox, 1.1), (ox + 0.95, -0.15), (ox - 0.95, -0.15)
    for end in (g1, g2, g3):
        c.segment(o, end, color="ink", width=1.3)
    g4 = (ox, -1.1)
    hashed(c, o, g4)
    c.label(o, r"\mathrm{C}", pos="center")
    for end, n, p in ((g1, order[0], "above"), (g2, order[1], "right"),
                      (g3, order[2], "left"), (g4, order[3], "below")):
        c.circle(end, 0.2, fill="light", color="ink", width=1.0)
        c.text(end, n, pos="center", size="footnotesize")
    if sense == "R":
        curved_arrow(c, o, 0.62, 150, 30, color="accent")
    else:
        curved_arrow(c, o, 0.62, 30, 150, color="accent")


@figure("f3-05-cip-steps", size=(w(0.95), 2.8),
        alt="Two tetrahedral carbons side by side. On each the group ranked four, the lowest priority, points back on"
            " a hashed wedge, and groups one, two and three sit in front in small circles. On the left a red curved"
            " arrow runs from one to two to three clockwise, labelled R. On the right the same arrow runs"
            " anticlockwise, labelled S.")
def cip_steps(c):
    tetra(c, -1.9, ["1", "2", "3", "4"], "R")
    tetra(c, 1.9, ["1", "3", "2", "4"], "S")
    c.text((-1.9, -1.7), "clockwise: R", pos="below")
    c.text((1.9, -1.7), "anticlockwise: S", pos="below")
