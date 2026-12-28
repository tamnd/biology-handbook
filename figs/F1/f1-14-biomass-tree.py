"""F1, Chapter 14, fig:biomass-tree. The whole census drawn as areas: one block for each kingdom, its area its
biomass in gigatonnes of carbon. Plants fill four fifths, the bacteria make the next block, and the animals are a
corner sliver. Figures from Bar-On, Phillips and Milo [baron2018].
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-14-biomass-tree", size=(w(1), 3.3), aspect="equal",
        alt="A large square divided into blocks by area, each block a kingdom of life and its area its share of"
            " biomass. One huge block, about four fifths of the square, is marked plants, 450 gigatonnes of"
            " carbon. A smaller block is marked bacteria, 70. Three small blocks are marked fungi, 12, archaea,"
            " 7, and protists, 4. A tiny sliver in a corner is marked animals, 2, with a note that people are a"
            " small part of even that. The picture shows plants dominating, the microbes second, and the animals"
            " a corner sliver.")
def biomass_tree(c):
    # the unit of the canvas is one inch; every area is true to its number, out of the total of the six numbers
    side, x0, y0 = 3.2, 0.05, 0.05
    total = 450.0 + 70 + 12 + 7 + 4 + 2
    px, x1 = x0 + side * 450 / total, x0 + side

    def block(xa, ya, xb, yb, k):
        c.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], color="ink", width=0.9, fill=tint("ink", k))

    block(x0, y0, px, y0 + side, 0.78)
    c.text(((x0 + px) / 2, y0 + side / 2 + 0.1), "\\strut plants", pos="center", size="footnotesize")
    c.text(((x0 + px) / 2, y0 + side / 2 - 0.1), "\\strut 450", pos="center", size="footnotesize")
    y = y0 + side
    rows = [("bacteria 70", 70.0, 0.85, 2.05), ("fungi 12", 12.0, 0.92, 0.88), ("archaea 7", 7.0, 0.95, 0.66),
            ("protists 4", 4.0, 0.98, 0.44), ("animals 2", 2.0, 0.1, 0.22)]
    for name, v, k, ly in rows:
        h = side * v / (total - 450)
        block(px, y - h, x1, y, k)
        c.path([(x1 + 0.03, y - h / 2), (x1 + 0.2, ly), (x1 + 0.28, ly)], color="muted", width=0.7)
        c.text((x1 + 0.34, ly), "\\strut " + name, pos="right", size="footnotesize", gap=0)
        y -= h
    c.text((x1 + 0.34, 0.04), "\\strut people: a small part of these", pos="right", size="footnotesize", color="mutedtext", gap=0)
