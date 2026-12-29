"""F5, Chapter 4, fig:f5-04-boxes (01-when-the-dish-fills.md). The logistic equation as boxes and arrows."""

from _f5_04 import CODE, rule, sheet, w  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.95), 2.0)


@figure("f5-04-boxes", size=SIZE,
        alt="A diagram. A rounded box named fronds, N. A solid arrow from the left enters it, marked new fronds. A dashed"
            " arrow with a plus goes from the box back to the solid arrow and is marked more mothers. A second dashed"
            " arrow with a minus goes from the box to a small circle named free share, and a dashed arrow with a plus"
            " goes from the circle to the solid arrow.")
def boxes(c):
    sheet(c, *SIZE)
    rule(c, 0.35, 0.9, 4.2, 0.7, ("new fronds", ["fronds $N$"], "more mothers", "free share"))
