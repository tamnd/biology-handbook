"""A1, Chapter 16, fig:a1-16-estimates (04-thirty-million-from-nineteen-trees.md). Ten published estimates on a scale where
each step is ten times the last. The sources stand in the caption."""

import numpy as np

from _a1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
X0, STEP = 1.83, 0.755
M = 1e6
ROWS = [            # heading, or (name, low, high, middle)
    "arthropods of the tropics", ("Erwin 1982", None, None, 30), ("Hamilton 2010", 2.0, 7.4, 3.7),
    "arthropods of the Earth", ("Novotny 2002", 4, 6, None),
    "insects", ("Stork 2015", 2.6, 7.8, 5.5), ("Colwell 2026", 14, 20, None),
    "animals", ("Mora 2011", 6.8, 8.7, 7.77),
    "all life", ("Costello 2012", 1.8, 2.0, None), ("Mora 2011", 7.4, 10, 8.7), ("Li and Wiens 2023", 563, 2200, None), ("Larsen 2017", 1000, 6000, None),
]
assert sum(not isinstance(r, str) for r in ROWS) == 10
TICKS = (("1", "million"), ("10", "million"), ("100", "million"), ("1", "billion"), ("10", "billion"))


def place(millions):
    """The place of a number of species, in millions, on the scale."""
    return X0 + STEP * np.log10(millions)


@figure("a1-16-estimates", size=(W, H), aspect="equal",
        alt="A chart with a scale from 1 million to 10 billion species; each step is ten times the last. A dashed upright line"
            " marks the named animals at 1.49 million. Ten rows. Arthropods of the tropics: Erwin 1982 at 30 million; Hamilton"
            " 2010 from 2.0 to 7.4 million with a point at 3.7 million. Arthropods of the Earth: Novotny 2002 from 4 to 6"
            " million. Insects: Stork 2015 from 2.6 to 7.8 million with a point at 5.5; Colwell 2026 from 14 to 20 million."
            " Animals: Mora 2011 from 6.8 to 8.7 million with a point at 7.77. All life: Costello 2012 from 1.8 to 2.0 million;"
            " Mora 2011 from 7.4 to 10 million with a point at 8.7; Li and Wiens 2023 from 563 million to 2.2 billion; Larsen"
            " 2017 from 1 to 6 billion.")
def estimates(c):
    c.view(0, W, 0, H)
    base, d = 0.42, 0.185
    top = base + 0.13 + d * (len(ROWS) - 1)
    for k, (a, b) in enumerate(TICKS):
        x = X0 + STEP * k
        c.segment((x, base), (x, top + 0.1), color="light", width=0.5)
        c.segment((x, base - 0.04), (x, base + 0.04), color="ink", width=0.9)
        c.text((x, base - 0.13), f"\\strut {a} {b}", color="mutedtext") if k % 2 == 0 else c.text((x, base - 0.29), f"\\strut {a} {b}", color="mutedtext")
    c.segment((X0 - 0.06, base), (X0 + 4 * STEP + 0.1, base), color="ink", width=1.0)
    n = place(1.491321)
    c.segment((n, base), (n, top + 0.2), color="ink", width=1.0, dash="dashed")
    c.text((n + 0.05, top + 0.22), "\\strut named animals, 1.49 million", pos="right")
    for k, row in enumerate(ROWS):
        y = top - d * k
        if isinstance(row, str):
            c.text((0.0, y), "\\strut " + row, pos="right", color="mutedtext")
            continue
        name, low, high, middle = row
        c.text((0.14, y), "\\strut " + name, pos="right")
        if low:
            a, b = place(low), place(high)
            c.rounded_rect(a, y - 0.045, b, y + 0.045, 0.01, color="accent", width=0.8, fill=tint("accent", 0.55))
        if middle:
            c.point((place(middle), y), r=2.6, color="accent")
