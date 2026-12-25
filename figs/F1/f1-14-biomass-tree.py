"""F1, Chapter 14, fig:biomass-tree. The whole census drawn as areas: one block for each kingdom, its area its

biomass in gigatonnes of carbon. Plants fill four fifths, the bacteria make the next block, and the animals are a
corner sliver. Figures from Bar-On, Phillips and Milo [baron2018].
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-14-biomass-tree", size=(w(1), 3.1), aspect="auto",
        alt="A large square divided into blocks by area, each block a kingdom of life and its area its share of"
            " biomass. One huge block, about four fifths of the square, is marked plants, 450 gigatonnes of carbon."
            " A tall block in the right column is marked bacteria, 70. Below it four thin blocks are marked fungi"
            " 12, archaea 7, protists 4, and animals 2. The picture shows plants dominating, the bacteria second,"
            " and the animals a corner sliver of the living world.")
def biomass_tree(c):
    x0, x1 = 0.3, 8.3
    y0, y1 = 0.5, 8.5
    H = y1 - y0

    # Plants: the left block, width proportional to 450 of 545.
    px = x0 + (x1 - x0) * 450.0 / 545.0
    c.rounded_rect(x0, y0, px, y1, 0.04, color="ink", width=1.1, fill=tint("ink", 0.78))
    c.text(((x0 + px) / 2, (y0 + y1) / 2 + 0.3), "plants", pos="center", size="footnotesize")
    c.text(((x0 + px) / 2, (y0 + y1) / 2 - 0.3), "450", pos="center", size="footnotesize", color="mutedtext")

    # Right column: bacteria, fungi, archaea, protists, animals, stacked by height.
    blocks = [("bacteria", 70.0, 0.85), ("fungi", 12.0, 0.9), ("archaea", 7.0, 0.92),
              ("protists", 4.0, 0.94), ("animals", 2.0, 0.2)]
    total = sum(v for _, v, _ in blocks)
    y = y1
    centers = {}
    for name, v, k in blocks:
        h = H * v / total
        c.rounded_rect(px, y - h, x1, y, 0.03, color="ink", width=0.9, fill=tint("ink", k))
        centers[name] = y - h / 2
        y -= h

    # Bacteria labelled inside its tall block.
    c.text(((px + x1) / 2, centers["bacteria"] + 0.28), "bacteria", pos="center", size="footnotesize")
    c.text(((px + x1) / 2, centers["bacteria"] - 0.28), "70", pos="center", size="footnotesize", color="mutedtext")

    # The four thin blocks labelled to the right, spread so the text stays clear.
    rows = [("fungi 12", 2.55), ("archaea 7", 1.95), ("protists 4", 1.35), ("animals 2", 0.75)]
    for text, ly in rows:
        c.text((x1 + 0.4, ly), text, pos="right", size="footnotesize")
    c.segment((x1 + 0.12, y0), (x1 + 0.12, y0 + H * (12 + 7 + 4 + 2) / total), color="muted", width=0.7)
