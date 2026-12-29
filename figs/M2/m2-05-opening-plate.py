"""M2, Chapter 5, fig:m2-05-opening-plate. One dough, weighed before and after it rises, and a look into its wall."""

import math

from _m2_05 import GAS, card, dough, inch, lines, scale
from bhb.figlib import figure, tint


@figure("m2-05-opening-plate", size=(5.30, 2.62),
        alt="Three drawings. (a) A bowl on a kitchen scale, a little more than half full of flat dough; the scale shows"
            " 659 grams. (b) The same bowl after an hour: the dough stands as a dome over the edge and has round holes"
            " in it; the scale shows 658 grams. (c) A piece of the dough enlarged: large round bubbles, and oval yeast"
            " cells in the wall between them. Small arrows go from the cells into the bubbles.")
def draw(c):
    inch(c)
    for x, word, up in ((0.75, r"659\ \mathrm{g}", False), (2.45, r"658\ \mathrm{g}", True)):
        top = scale(c, (x, 0.0), word, w=1.35)
        dough(c, (x, top), w=1.30, risen=up)
    c.arrow((1.44, 1.30), (1.74, 1.30), color="muted", width=1.2)
    lines(c, (0.75, -0.10), "(a)~before", pos="below", gap=0)
    lines(c, (2.45, -0.10), "(b)~one hour later", pos="below", gap=0)
    # the wall of a few bubbles
    x0, x1, y0, y1 = 3.50, 5.18, 0.0, 1.95
    card(c, x0, y0, x1, y1, fill=tint("membrane", 0.72), color="ink", width=1.0, r=0.10)
    for x, y, r in ((3.96, 1.40, 0.36), (4.78, 1.52, 0.27), (4.62, 0.62, 0.42), (3.80, 0.42, 0.22)):
        c.circle((x, y), r, fill="white", color="ink", width=0.8)
    lines(c, (3.96, 1.40), "gas", pos="center")
    lines(c, (4.62, 0.62), "gas", pos="center")
    for x, y, a, ways in ((4.39, 1.17, 40, (160, -75)), (4.08, 0.86, -30, (100, -10)), (5.02, 1.12, 20, (118, -128))):
        k = math.radians(a)
        pts = [(x + 0.085 * math.cos(t) * math.cos(k) - 0.062 * math.sin(t) * math.sin(k),
                y + 0.085 * math.cos(t) * math.sin(k) + 0.062 * math.sin(t) * math.cos(k))
               for t in [2 * math.pi * j / 20 for j in range(20)]]
        c.path(pts, closed=True, fill=tint("membrane", 0.15), color="ink", width=0.8)
        for w in ways:
            d = (math.cos(math.radians(w)), math.sin(math.radians(w)))
            c.arrow((x + 0.10 * d[0], y + 0.10 * d[1]), (x + 0.27 * d[0], y + 0.27 * d[1]), color=GAS, width=1.1)
    lines(c, (4.34, -0.10), "(c)~yeast in the wall", pos="below", gap=0)
