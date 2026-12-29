"""M2, Chapter 10, fig:m2-10-x-and-mosaic. A family, and the two kinds of red cells of a woman with one variant copy."""

import math
import random

from _m2_10 import CELL_EDGE, chromo, inch, lines
from bhb.figlib import figure


@figure("m2-10-x-and-mosaic", size=(5.29, 3.0),
        alt="Panel a: a father with one plain X and a Y, a mother with one plain X and one marked X. Four children stand below:"
            " a daughter with two plain X, a daughter with one marked X, a son with a plain X, a son with a marked X who has"
            " the deficiency. Panel b: a group of red cells of a woman with one marked X. About half are filled dark, with"
            " much G6PD, and half are pale, with little.")
def draw(c):
    inch(c)
    c.text((0.0, 2.62), "(a)", pos="right", gap=0)
    for x, word, second, mark in ((0.95, "father", "Y", False), (2.15, "mother", "X", True)):
        chromo(c, x - 0.13, 2.10, "X", h=0.40)
        chromo(c, x + 0.13, 2.10, second, marked=mark, h=0.40)
        c.text((x, 2.42), word, pos="center")
    c.path([(1.28, 2.10), (1.82, 2.10)], color="muted", width=1.0)
    c.path([(1.55, 2.10), (1.55, 1.66)], color="muted", width=1.0)
    xs = (0.36, 1.15, 1.94, 2.73)
    c.path([(xs[0], 1.66), (xs[-1], 1.66)], color="muted", width=1.0)
    kids = (("daughter", "X", False, "much|G6PD"), ("daughter", "X", True, "two kinds|of cells"), ("son", "Y", False, "much|G6PD"),
            ("son", "Y", True, "little|G6PD"))
    for x, (word, second, mark, end) in zip(xs, kids):
        c.path([(x, 1.66), (x, 1.44)], color="muted", width=1.0)
        chromo(c, x - 0.13, 1.18, "X", marked=mark, h=0.40)
        chromo(c, x + 0.13, 1.18, second, h=0.40)
        c.text((x, 0.80), word, pos="center")
        lines(c, (x, 0.42), end, color="protein" if mark else "ink")
    # (b)
    c.text((3.38, 2.62), "(b)", pos="right", gap=0)
    random.seed(11)
    spots = [(3.60 + 0.31 * i + 0.155 * (j % 2), 2.20 - 0.275 * j) for j in range(6) for i in range(5 if j % 2 else 6)]
    dark = set(random.sample(range(len(spots)), len(spots) // 2))
    for k, (x, y) in enumerate(spots):
        on = k in dark
        c.circle((x, y), 0.125, fill="#b5524a" if on else "#fbe9e6", color=CELL_EDGE, width=1.0)
        c.circle((x, y), 0.055, fill="#c9756d" if on else "#ffffff", color=None)
    assert all(math.hypot(a[0] - b[0], a[1] - b[1]) > 0.25 for a in spots for b in spots if a is not b)
    for x, fill, word in ((3.62, "#b5524a", "much G6PD"), (3.62, "#fbe9e6", "little G6PD")):
        y = 0.44 if fill == "#b5524a" else 0.18
        c.circle((x, y), 0.08, fill=fill, color=CELL_EDGE, width=1.0)
        c.text((x + 0.08, y), word, pos="right", gap=3)
