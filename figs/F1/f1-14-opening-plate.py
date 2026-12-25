"""F1, Chapter 14, fig:opening-plate. The living world weighed in carbon: one square for all life, filled mostly

by plants, with the microbes next and the animals a corner sliver with people a dot inside it. Figures from Bar-On,
Phillips and Milo [baron2018].
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-14-opening-plate", size=(w(1), 3.3), aspect="auto",
        alt="One square stands for all life on Earth, about 550 gigatonnes of carbon, filled almost entirely by a"
            " large block marked plants, about 450. A column at the right holds the microbes, bacteria about 70,"
            " with thin slivers for fungi, archaea and protists. A tiny square in the bottom corner is marked"
            " animals, about 2, with a dot inside it marked people. A caption reads the living world by weight is"
            " mostly plants, the animals a sliver, and people a dot within the sliver.")
def opening_plate(c):
    x0, x1 = 0.4, 8.4
    y0, y1 = 0.6, 8.6
    H = y1 - y0

    c.text(((x0 + x1) / 2, y1 + 0.9), "all life on Earth", pos="center", size="footnotesize")
    c.text(((x0 + x1) / 2, y1 + 0.45), "about 550 gigatonnes of carbon", pos="center", size="footnotesize",
           color="mutedtext")

    px = x0 + (x1 - x0) * 450.0 / 545.0
    c.rounded_rect(x0, y0, px, y1, 0.04, color="ink", width=1.1, fill=tint("ink", 0.8))
    c.text(((x0 + px) / 2, (y0 + y1) / 2 + 0.3), "plants", pos="center", size="footnotesize")
    c.text(((x0 + px) / 2, (y0 + y1) / 2 - 0.3), "450", pos="center", size="footnotesize", color="mutedtext")

    blocks = [("bacteria", 70.0, 0.87), ("fungi", 12.0, 0.91), ("archaea", 7.0, 0.93),
              ("protists", 4.0, 0.95), ("animals", 2.0, 0.15)]
    total = sum(v for _, v, _ in blocks)
    y = y1
    for name, v, k in blocks:
        h = H * v / total
        c.rounded_rect(px, y - h, x1, y, 0.03, color="ink", width=0.9, fill=tint("ink", k))
        if name == "bacteria":
            c.text(((px + x1) / 2, y - h / 2 + 0.25), "bacteria", pos="center", size="footnotesize")
            c.text(((px + x1) / 2, y - h / 2 - 0.25), "70", pos="center", size="footnotesize", color="mutedtext")
        if name == "animals":
            c.point(((px + x1) / 2, y - h / 2), color="white", r=1.4)
        y -= h

    # The animals sliver called out, with people a dot inside it.
    ay = H * 2.0 / total / 2 + y0
    c.segment((x1 + 0.1, ay), (x1 + 0.7, ay - 0.1), color="muted", width=0.7)
    c.text((x1 + 0.8, ay + 0.2), "animals 2", pos="right", size="footnotesize")
    c.text((x1 + 0.8, ay - 0.35), "people a dot", pos="right", size="footnotesize", color="mutedtext")
