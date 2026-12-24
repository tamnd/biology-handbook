"""F3, Chapter 15, fig:monomer-polymer. One unit, a chain of units, and a chain long enough to be a molecule."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "Three drawings left to right joined by arrows. On the left, one small shape labelled a monomer, one unit, with two small marks on its sides where it can join. In the middle, five of the shapes joined in a line through those marks, labelled a polymer, a chain of units. On the right, a long wavy line of many of the shapes, folded back on itself, labelled a macromolecule, a chain large enough to hold its own shape. A caption reads one unit, a chain of units, and a chain so long it is a molecule of its own kind."


def unit(c, cx, cy, r=0.26, color="ink"):
    """A small rounded unit with a join mark on the left and the right."""
    c.circle((cx, cy), r, color=color, width=0.9, fill="white")
    c.segment((cx - r, cy), (cx - r - 0.12, cy), color="muted", width=0.8)
    c.segment((cx + r, cy), (cx + r + 0.12, cy), color="muted", width=0.8)


@figure("f3-15-monomer-polymer", size=(w(0.9), 2.0), aspect="auto", alt=ALT)
def monomer_polymer(c):
    # left: one monomer
    unit(c, 1.0, 3.3, r=0.3)
    c.text((1.0, 2.6), "a monomer, one unit", pos="center", size="footnotesize", color="ink")
    # middle: a short chain of five units
    xs = [3.1, 3.72, 4.34, 4.96, 5.58]
    for i, x in enumerate(xs):
        unit(c, x, 3.3, r=0.24)
        if i:
            c.segment((xs[i - 1] + 0.24, 3.3), (x - 0.24, 3.3), color="ink", width=0.9)
    c.text((4.34, 2.6), "a polymer, a chain of units", pos="center", size="footnotesize", color="ink")
    # right: a long folded chain
    pts = [(7.0, 3.1), (7.5, 3.6), (8.0, 3.1), (8.5, 3.6), (8.9, 3.1),
           (8.9, 3.0), (8.4, 2.6), (7.9, 3.0), (7.4, 2.6), (7.0, 3.0)]
    c.spline(pts, color="accent", width=1.1)
    for p in pts[:5] + pts[6:]:
        c.point(p, color="ink", r=1.6)
    c.text((7.95, 2.1), "a macromolecule,", pos="center", size="footnotesize", color="ink")
    c.text((7.95, 1.8), "a chain large enough to hold its own shape", pos="center", size="footnotesize", color="ink")
    # arrows between the three
    c.arrow((1.55, 3.3), (2.5, 3.3), color="muted", width=0.8)
    c.arrow((6.0, 3.3), (6.75, 3.3), color="muted", width=0.8)
    c.text((4.4, 1.3), "one unit, a chain of units, and a chain so long it is a molecule of its own kind",
           pos="center", size="footnotesize", color="mutedtext")
