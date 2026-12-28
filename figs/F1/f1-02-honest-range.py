"""F1, Chapter 2, fig:honest-range. A false point against an honest range on the same scale of trillions of cells.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-honest-range", size=(w(0.85), 2.3), aspect="auto",
        alt="Two ways to report the cell count, one above the other on the same scale of trillions from 0 to"
            " 40. The upper way is a single sharp point at 37.2 trillion, labelled a false point: it claims a"
            " digit nobody knows. The lower way is a shaded band from about 20 to 40 trillion with a tick at 30"
            " in the middle, labelled an honest range: a low, a middle and a high.")
def honest_range(c):
    c.number_line(0, 40, step=10, y=0, size="footnotesize")
    c.text((20, 1.9), "cells in one body (trillions)", pos="center", size="footnotesize", color="muted")
    # the false point
    c.segment((37.2, 0), (37.2, 1.0), color="ink", width=0.6, dash="dashed")
    c.point((37.2, 1.0), color="ink", r=2.6)
    c.text((37.2, 1.05), "$37.2$: a false point", pos="above", size="small")
    # the honest range
    c.region([(20, -1.5), (40, -1.5), (40, -0.8), (20, -0.8)], color="accent")
    c.segment((20, -1.15), (40, -1.15), color="accent", width=1.2)
    c.tick((20, -1.15), (0, 1), length=7, color="accent")
    c.tick((40, -1.15), (0, 1), length=7, color="accent")
    c.point((30, -1.15), color="accent", r=2.6)
    c.text((30, -1.6), "$20$ to $40$: an honest range", pos="below", size="small", color="accent")
