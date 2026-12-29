"""L1, Chapter 13, fig:l1-13-area-doubling (03-diversity-of-a-larger-square.md). Blocks that double, and the species in them."""

import math

from _l1_13 import BLOCKS, CODE, chart, w  # noqa: F401
from bhb.figlib import figure, tint

SIZES = [(1, 1), (2, 1), (2, 2), (4, 2), (4, 4), (8, 4)]
TEXT = [(0.5, 0.5, "1"), (1.5, 0.5, "2"), (1, 1.5, "4"), (3, 1, "8"), (2, 3, "16"), (6, 2, "32")]


@figure("l1-13-area-doubling", size=(w(1), 2.75), panels=2, cols=2, aspect="auto", share=False,
        alt="Panel a: a rectangle of ten by five squares, each square one hectare. In its lower left corner a block of 1 square lies inside a block of 2, this inside 4, then 8, 16 and 32. Panel b: a graph with the number of doublings from 0"
            " to 5 and the number of species from 0 to 250. Six dots, at 91, 118, 144, 169, 193 and 216 species, lie close to a straight dashed line.")
def area_doubling(a, b):
    a.view(-0.3, 10.3, -2.6, 7.6)
    for k, (x, y) in reversed(list(enumerate(SIZES))):
        a.polygon([(0, 0), (x, 0), (x, y), (0, y)], fill=tint("accent", 0.45 + 0.09 * k), color="accent", width=1.0)
    for x in range(11):
        a.segment((x, 0), (x, 5), color="muted", width=0.3)
    for y in range(6):
        a.segment((0, y), (10, y), color="muted", width=0.3)
    for x, y in reversed(SIZES):
        a.polygon([(0, 0), (x, 0), (x, y), (0, y)], color="accent", width=1.2)
    for x, y, t in TEXT:
        a.label((x, y), t, pos="center", halo=True)
    a.segment((0, -0.7), (10, -0.7), color="ink", width=0.9)
    for x in (0, 10):
        a.segment((x, -0.95), (x, -0.45), color="ink", width=0.9)
    a.text((5, -0.8), "\\strut 1 kilometre", pos="below", gap=2)
    a.caption = "blocks that double"
    chart(b, (0, 5), (0, 250), "number of doublings", "species in the block", (0, 1, 2, 3, 4, 5), (0, 50, 100, 150, 200, 250), over=(0.25, 8))
    b.path([(0, 91), (5, 91 + 25 * 5)], color="muted", width=1.1, dash="dashed")
    b.points([(math.log2(h), s) for h, s in BLOCKS], color="accent", r=2.4)
    b.caption = "species in them"
