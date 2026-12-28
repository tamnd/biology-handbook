"""F1, Chapter 14, fig:opening-plate. The living world weighed in carbon: one square for all life, filled mostly
by plants, with the microbes next and the animals a corner sliver with people a dot inside it. Figures from Bar-On,
Phillips and Milo [baron2018].
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-14-opening-plate", size=(w(1), 3.55), aspect="equal",
        alt="A single square stands for all the life on Earth, about 550 gigatonnes of carbon, filled almost"
            " entirely by one large block marked plants, about 450. A thin strip at the side holds the microbes,"
            " bacteria about 70, with smaller slivers for fungi, archaea and protists. At the far corner a tiny"
            " square, too small to hold its own label, is marked animals, about 2, and a dot inside it marks"
            " people. All figures are gigatonnes of carbon from the census of 2018.")
def opening_plate(c):
    # the unit of the canvas is one inch; every area is true to its number, out of the total of the six numbers
    side, x0, y0 = 2.9, 0.05, 0.26
    total = 450.0 + 70 + 12 + 7 + 4 + 2
    px, x1 = x0 + side * 450 / total, x0 + side

    def block(xa, ya, xb, yb, k):
        c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color="ink", width=0.9, fill=tint("ink", k))

    block(x0, y0, px, y0 + side, 0.78)
    c.text(((x0 + px) / 2, y0 + side / 2 + 0.1), "\\strut plants", pos="center", size="footnotesize")
    c.text(((x0 + px) / 2, y0 + side / 2 - 0.1), "\\strut 450", pos="center", size="footnotesize")
    c.text((x0 + side / 2, y0 + side + 0.33), "\\strut all life on Earth", pos="center", size="footnotesize")
    c.text((x0 + side / 2, y0 + side + 0.14), "\\strut about 550 gigatonnes of carbon", pos="center", size="footnotesize",
           color="mutedtext")
    y = y0 + side
    for name, v, k, ly in (("bacteria 70", 70.0, 0.85, 2.0), ("fungi 12", 12.0, 0.92, 1.1), ("archaea 7", 7.0, 0.95, 0.85),
                           ("protists 4", 6.0, 0.98, None)):
        h = side * v / (total - 450)
        block(px, y - h, x1, y, k)
        if name != "protists 4":
            c.path([(x1 + 0.03, y - h / 2), (x1 + 0.2, ly), (x1 + 0.28, ly)], color="muted", width=0.7)
            c.text((x1 + 0.34, ly), "\\strut " + name, pos="right", size="footnotesize", gap=0)
        y -= h
    # the last row is shared by the protists and, in the corner, the animals; the dot has the true area of people
    xa = x1 - (x1 - px) / 3
    block(xa, y0, x1, y0 + h, 0.1)
    c.point(((xa + x1) / 2, y0 + h / 2), color="white", r=1.2)
    c.segment(((px + xa) / 2, y0 - 0.02), ((px + xa) / 2, y0 - 0.1), color="muted", width=0.7)
    c.text(((px + xa) / 2, y0 - 0.19), "\\strut protists 4", pos="center", size="footnotesize")
    c.path([(x1 + 0.03, y0 + 0.08), (x1 + 0.2, y0 + 0.16), (x1 + 0.28, y0 + 0.16)], color="muted", width=0.7)
    c.text((x1 + 0.34, y0 + 0.16), "\\strut animals 2", pos="right", size="footnotesize", gap=0)
    c.text((x1 + 0.34, y0 - 0.02), "\\strut people: the white dot", pos="right", size="footnotesize", color="mutedtext", gap=0)
