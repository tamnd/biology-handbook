"""F3, Chapter 12, fig:chapter-map. The five stops of the chapter."""

import math

from _f3_12 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.1, "The alpha\ncarbon"),
    (3.6, "The enol and\nthe enolate"),
    (6.1, "The aldol\nreaction"),
    (8.5, "Cutting a\nsugar in two"),
    (11.0, "The thioester and\nthe Claisen"),
]

ALT = ("A path with five stops, left to right. The alpha carbon, a carbonyl with the next carbon marked and one of its"
       " hydrogens coloured. The enol and the enolate, a carbon-to-carbon double bond with an O H, and the same with a"
       " negative charge shared with the oxygen. The aldol reaction, two carbons joined by a new bond with an O H on"
       " the far carbon. Cutting a sugar in two, a six-carbon chain breaking into two three-carbon pieces. The"
       " thioester and the Claisen condensation, a carbonyl joined to a sulfur with a two-carbon unit coming off. The"
       " last stop is drawn a little larger.")


@figure("f3-12-chapter-map", size=(w(0.95), 2.6), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.5
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 4 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.36), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a carbonyl with the next carbon and a coloured H
    double_bond(c, (1.1, y + 0.12), (1.1, y - 0.12), color="ink", width=0.7)
    c.label((1.1, y + 0.2), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.label((1.1, y - 0.2), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.point((0.82, y - 0.2), color="accent", r=1.5)
    # stop 2: C=C with an OH and a minus
    double_bond(c, (3.42, y + 0.02), (3.7, y + 0.02), color="ink", width=0.7)
    c.label((3.8, y + 0.02), r"\mathrm{OH}", pos="left", size="scriptsize", color="ink")
    c.label((3.4, y - 0.22), r"-", pos="center", size="scriptsize", color="accent")
    # stop 3: two carbons joined, OH on the far one
    c.point((5.95, y + 0.02), color="ink", r=1.5)
    c.segment((5.98, y + 0.02), (6.22, y + 0.02), color="ink", width=0.8)
    c.point((6.25, y + 0.02), color="ink", r=1.5)
    c.label((6.25, y + 0.26), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    # stop 4: a six-carbon chain breaking in two
    c.segment((8.2, y + 0.02), (8.5, y + 0.02), color="ink", width=0.8)
    c.segment((8.52, y + 0.02), (8.8, y + 0.02), color="ink", width=0.8)
    c.spline([(8.44, y + 0.18), (8.51, y + 0.02), (8.44, y - 0.14)], color="accent", width=0.8)
    # stop 5: a carbonyl joined to a sulfur, a two-carbon unit off
    double_bond(c, (10.78, y + 0.14), (10.78, y - 0.02), color="ink", width=0.7)
    c.label((10.78, y + 0.24), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.label((10.78, y - 0.12), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.segment((10.9, y - 0.12), (11.14, y - 0.12), color="ink", width=0.8)
    c.label((11.26, y - 0.12), r"\mathrm{S}", pos="center", size="scriptsize", color="accent")
