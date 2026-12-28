"""F1, Chapter 12, fig:opening-plate. One bacterium doubles to the mass of the Earth in 132 steps on paper, about
44 hours, but a real flask runs out of food after about 40 doublings. Cell and Earth masses from Milo and Phillips
[milo2015].
"""

import math

from _f1_12 import CODE, bacterium, flask, w  # noqa: F401
from _f1_shapes import earth
from bhb.figlib import figure


def crowd(c, x, y, n):
    """A round crowd of n cells."""
    for k in range(n):
        r, a = 0.031 * math.sqrt(k + 0.5), k * math.pi * (3 - math.sqrt(5))
        c.point((x + r * math.cos(a), y + r * math.sin(a)), color="ink", r=1.35)


@figure("f1-12-opening-plate", size=(w(1), 2.5), aspect="equal",
        alt="On the left a single tiny bacterium, drawn as a small rod with a label that reads one cell, about"
            " one picogram. A row of arrows marked doubling leads to the right, each step twice the last, and"
            " the drawn cells grow into a dark crowd. On the far right a globe of the Earth, labelled the mass"
            " of the Earth, about six times ten to the twenty-four kilograms. A large number between them reads"
            " 132 doublings, about 44 hours. Below the row a flask holds a thin layer of cells with a line"
            " marked the culture runs out of food at about forty doublings, far short of the Earth. The picture"
            " shows that doubling is so fast on paper that a single bacterium would outweigh the Earth in under"
            " two days, and that food, waste and space stop it long before.")
def opening_plate(c):
    # the unit of the canvas is one inch; the row: one cell, doubling to the Earth
    bacterium(c, 0.33, 1.96, s=0.22)
    c.text((0.38, 1.6), "\\strut one cell", pos="center", size="footnotesize")
    c.text((0.38, 1.42), "\\strut $\\approx$ 1 pg", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.3, 2.38), "\\strut doubling every 20 minutes", pos="center", size="footnotesize", color="mutedtext")
    for x, n in ((1.0, 2), (1.27, 4), (1.6, 8), (2.0, 16), (2.5, 32), (3.15, 64)):
        crowd(c, x, 1.97, n)
    c.segment((0.95, 1.62), (3.95, 1.62), color="ink", width=1.0, arrow="->")
    c.text((2.3, 1.43), "\\strut 132 doublings, about 44 hours", pos="center", size="footnotesize")
    earth(c, 4.6, 1.93, 0.44)
    c.text((4.6, 1.35), "\\strut the Earth", pos="center", size="footnotesize")
    c.text((4.6, 1.17), "\\strut $\\approx 6 \\times 10^{24}$ kg", pos="center", size="footnotesize", color="mutedtext")
    # the limit below
    flask(c, 0.55, 0.36, s=0.5, level=0.25)
    for k, words in enumerate(("a real flask runs out of food", "after about 40 doublings,", "far short of the Earth")):
        c.text((1.2, 0.72 - 0.19 * k), "\\strut " + words, pos="right", size="footnotesize",
               color="mutedtext" if k else "ink", gap=0)
