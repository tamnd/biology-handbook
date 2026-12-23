"""F3, Chapter 10, fig:chapter-map. The six stops of the chapter."""

import math

from _f3_10 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "The carbon-to-\noxygen double bond"),
    (3.1, "A nucleophile\nadds to the carbon"),
    (5.2, "Adding water\nand an alcohol"),
    (7.1, "The ring\nof glucose"),
    (9.1, "A second alcohol,\nthe acetal"),
    (11.1, "The carbonyl\nin the cell"),
]

ALT = ("A path with six stops, left to right. The carbon-to-oxygen double bond, a C and an O joined by a double line"
       " with a plus on the carbon and a minus on the oxygen. A nucleophile adds to the carbon, a lone pair landing on"
       " the carbon. Adding water and an alcohol, a small H O H and an R O H above a carbonyl. The ring of glucose, a"
       " six-membered ring. A second alcohol, the acetal, two rings joined by an oxygen. The carbonyl in the cell, a"
       " hub with arrows pointing out. The last stop is drawn a little larger.")


@figure("f3-10-chapter-map", size=(w(0.95), 2.6), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.45
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.36), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: C=O with a plus and a minus
    double_bond(c, (0.78, y), (1.14, y), color="ink", width=0.7)
    c.label((0.74, y + 0.02), r"\mathrm{C}", pos="left", size="scriptsize", color="ink")
    c.label((1.22, y + 0.02), r"\mathrm{O}", pos="right", size="scriptsize", color="ink")
    c.label((0.74, y - 0.24), r"\delta^+", pos="center", size="scriptsize", color="accent")
    c.label((1.26, y - 0.24), r"\delta^-", pos="center", size="scriptsize", color="accent")
    # stop 2: a lone pair landing on the carbon
    c.point((3.1, y - 0.06), color="ink", r=1.6)
    c.point((2.86, y + 0.24), color="accent", r=1.3)
    c.point((2.96, y + 0.24), color="accent", r=1.3)
    c.arrow((2.95, y + 0.16), (3.08, y + 0.02), color="accent", width=0.7)
    # stop 3: H2O and ROH above a carbonyl
    c.label((5.2, y + 0.24), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="ink")
    double_bond(c, (5.02, y - 0.12), (5.38, y - 0.12), color="ink", width=0.7)
    # stop 4: a six-membered ring
    hx = [(7.1 + 0.26 * math.cos(math.radians(a)), y + 0.26 * math.sin(math.radians(a)))
          for a in (90, 30, -30, -90, -150, 150)]
    c.polygon(hx, color="ink", width=0.7)
    # stop 5: two small rings joined by an oxygen
    c.circle((8.85, y + 0.02), 0.16, color="ink", width=0.7)
    c.circle((9.4, y + 0.02), 0.16, color="ink", width=0.7)
    c.label((9.12, y + 0.02), r"\mathrm{O}", pos="center", size="scriptsize", color="accent")
    # stop 6: a hub with arrows out
    c.point((11.1, y + 0.04), color="ink", r=1.8)
    for a in (40, 110, 180, 250, 320):
        d = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.arrow((11.1 + 0.1 * d[0], y + 0.04 + 0.1 * d[1]),
                (11.1 + 0.34 * d[0], y + 0.04 + 0.34 * d[1]), color="accent", width=0.6)
