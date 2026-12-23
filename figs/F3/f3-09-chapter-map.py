"""F3, Chapter 9, fig:chapter-map. The six stops of the chapter."""

from _f3_09 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "Making a\ndouble bond"),
    (3.0, "Adding across\na double bond"),
    (5.1, "Each other's\nreverse"),
    (7.1, "Water that leaves\nand returns"),
    (9.1, "Which end takes\nwhich group"),
    (11.1, "The double bond\nin the cell"),
]

ALT = ("A path with six stops, left to right. Making a double bond, two groups leaving a pair of carbons. Adding"
       " across a double bond, a group landing on a double bond. Each other's reverse, two arrows curving in opposite"
       " directions. Water that leaves and returns, a small water molecule above a double arrow. Which end takes"
       " which group, a double bond with a label on each carbon. The double bond in the cell, a ring and a chain."
       " The last stop is drawn a little larger.")


@figure("f3-09-chapter-map", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.3
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.34), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: two groups leaving a double bond
    double_bond(c, (0.8, y - 0.02), (1.2, y - 0.02), color="accent", width=0.7)
    c.path([(0.8, y - 0.02), (0.68, y + 0.2)], color="muted", width=0.7, dash="dashed")
    c.path([(1.2, y - 0.02), (1.32, y + 0.2)], color="muted", width=0.7, dash="dashed")
    # stop 2: a group landing on a double bond
    double_bond(c, (2.82, y + 0.06), (3.22, y + 0.06), color="ink", width=0.7)
    c.arrow((3.0, y + 0.3), (3.0, y + 0.12), color="accent", width=0.7)
    # stop 3: two arrows curving opposite ways
    c.spline([(4.82, y + 0.1), (5.1, y + 0.22), (5.38, y + 0.1)], color="accent", width=0.7, arrow="->")
    c.spline([(5.38, y - 0.1), (5.1, y - 0.22), (4.82, y - 0.1)], color="ink", width=0.7, arrow="->")
    # stop 4: a water molecule above a double arrow
    c.label((7.1, y + 0.18), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="ink")
    c.arrow((6.92, y - 0.08), (7.28, y - 0.08), color="muted", width=0.6)
    # stop 5: a double bond with a label on each carbon
    double_bond(c, (8.9, y + 0.02), (9.3, y + 0.02), color="ink", width=0.7)
    c.point((8.9, y + 0.02), color="accent", r=1.6)
    c.point((9.3, y + 0.02), color="muted", r=1.6)
    # stop 6: a ring and a chain
    c.circle((10.95, y + 0.04), 0.12, color="ink", width=0.7)
    c.path([(11.15, y + 0.04), (11.35, y + 0.14), (11.35, y - 0.06)], color="accent", width=0.7)
