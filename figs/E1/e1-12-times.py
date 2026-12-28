"""E1, Chapter 12, fig:e1-12-times (08-new-species-across-scales.md). How long the cases took, on an axis of powers of ten.
Sources: refs/dodd1989, kovarik2005, mattsson2022, meier2017, knowlton1998, price2002."""

import math

from _e1_12 import CODE, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [  # name, from, to (years), note, dates written down?
    ("flies on two foods", 1, None, "partial barrier", True),
    ("new goatsbeards", 1, 80, "full barrier", True),
    ("apple maggot fly", 170, None, "partial barrier", True),
    ("cichlids of the Victoria region", 1, 150_000, "over 700 species", False),
    ("snapping shrimps", 3e6, 18e6, "partial or full barrier", False),
    ("birds", 1e6, 55e6, "some hybrids still live", False),
]
X0, X8, TOP, FOOT = 0.45, 12.9, 8.3, 0.95


def x(v):
    return X0 + (X8 - X0) * math.log10(v) / 8


@figure("e1-12-times", size=(w(1), 8.6 / 2.54), aspect="equal",
        alt="A time axis on which each step is ten times the one before, from 1 year to 100 million years. Six rows with"
            " a mark or a bar. Flies on two foods: a dot at 1 year, partial barrier. New goatsbeards: a bar up to about"
            " 80 years, full barrier. Apple maggot fly: a dot near 170 years, partial barrier. Cichlids near Lake"
            " Victoria: a bar up to 150,000 years, more than 700 species. Snapping shrimps: a bar from 3 to 18 million"
            " years, partial or full barrier. Birds: a bar from about 1 million to 55 million years, some hybrids still"
            " live. Filled marks rest on written dates, and hollow bars are estimates.")
def times(c):
    sheet(c, 13.4, 8.6)
    for k in range(9):
        xx = x(10 ** k)
        c.segment((xx, FOOT), (xx, TOP), color="light", width=0.5, layer=0)
        c.segment((xx, FOOT), (xx, FOOT - 0.1), color="ink", width=0.8)
    c.segment((X0, FOOT), (X8, FOOT), color="ink", width=0.9)
    for k, s in ((0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1 million"),
                 (8, "100 million")):
        words(c, x(10 ** k), FOOT - 0.38, s, pos="center")
    words(c, (X0 + X8) / 2, 0.12, "years")
    for k, (name, lo, hi, note, dated) in enumerate(ROWS):
        y = 7.4 - 1.17 * k
        if hi is None:
            c.circle((x(lo), y), 0.14, fill="accent", color="ink", width=0.8)
        else:
            box(c, x(lo), y - 0.14, x(hi), y + 0.14, fill="accent" if dated else "white", edge="accent", width=1.3)
        if lo >= 1e6:
            words(c, x(lo) - 0.2, y - 0.25, note, pos="left", color="mutedtext", halo=True)
            words(c, x(lo) - 0.2, y + 0.23, name, pos="left", halo=True)
        else:
            at = x(hi or lo) + 0.3
            words(c, at, y - 0.25, note, pos="right", color="mutedtext", halo=True)
            words(c, at, y + 0.23, name, pos="right", halo=True)
