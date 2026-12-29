"""F7, Chapter 10, fig:f7-10-colonies. A dish with blue and white colonies, and what each colour says."""

import numpy as np
from _f7_10 import BLUE, CODE, GREEN, ORANGE, at, bow, card, colony, dish, gene, inch, lines, spread  # noqa: F401
from bhb.figlib import figure


def carrier(c, x, y, r, kind):
    bow(c, x, y, r, 0, 360, width=2.0)
    if kind == "empty":
        gene(c, x, y, r, -50, 50, 0.08, "ink")
    else:
        gene(c, x, y, r, -78, -38, 0.08, "ink", blunt=True)
        gene(c, x, y, r, 38, 78, 0.08, "ink")
        if kind == "right":
            gene(c, x, y, r, -32, 32, 0.08, BLUE)
        elif kind == "turned":
            gene(c, x, y, r, 32, -32, 0.08, BLUE)
        else:
            gene(c, x, y, r, -14, 14, 0.08, ORANGE, striped=False)


@figure(
    "f7-10-colonies",
    size=(5.29, 3.3),
    alt=(
        "Left, a round dish with sixteen white and nine blue colonies. Right, four cards. Blue colony: the colour gene in the ring is whole. White colony, right: a blue gene cuts the colour gene in two. "
        "White colony, turned: the blue gene is in, but it points the other way. White colony, wrong piece: a short orange scrap cuts the colour gene."
    ))
def colonies(c):
    inch(c, 5.29, 3.3)
    dish(c, 0.98, 1.72, 0.92)
    for k, p in enumerate(spread(25, 0.74, 8, 0.2)):
        colony(c, 0.98 + p[0], 1.72 + p[1], 0.055, "blue" if k % 11 in (0, 3, 6, 9) else "white")
    lines(c, (0.98, 0.44), "each spot grew|from one cell")
    cards = (("blue", "empty", "colour gene whole"), ("white", "right", "the gene is in"), ("white", "turned", "in, but turned"), ("white", "scrap", "a wrong piece"))
    for k, (kind, ring, word) in enumerate(cards):
        x0, y0 = 2.1 + (k % 2) * 1.6, 1.7 - (k // 2) * 1.6
        card(c, x0, y0, x0 + 1.5, y0 + 1.52)
        colony(c, x0 + 0.24, y0 + 1.26, 0.1, kind)
        carrier(c, x0 + 0.84, y0 + 0.86, 0.4, ring)
        lines(c, (x0 + 0.75, y0 + 0.18), word)
