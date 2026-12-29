"""L1, Chapter 17, fig:l1-17-climb. How far the warming asks species to climb and how far they went: 102 moths of Mount
Kinabalu (Chen and co-workers, 2009) and 65 birds of the Cerro de Pantiacolla (Freeman and co-workers, 2018)."""

import math

from _l1_17 import CODE, box, frame, tint, w, words
from bhb.figlib import figure

W, H = w(0.95), 3.0
ROWS = [(("moths of Kinabalu", "1965 to 2007"), 0.7 / 0.55 * 100, 67, 166 / math.sqrt(102)), (("birds of Pantiacolla", "1985 to 2017"), 75, 40, 98 / math.sqrt(65))]


@figure("l1-17-climb", size=(W, H), aspect="equal",
        alt="Bars of metres climbed. Moths of Kinabalu: the warming asks for 127, measured 67 with an interval from 34 to 100. Birds of Pantiacolla: the warming asks for 75, measured 40 with"
            " an interval from 16 to 64.")
def climb(c):
    c.view(0, W, 0, H)
    f = frame(c, (0, 1), (0, 140), "", "metres climbed", xticks=(), yticks=(0, 20, 40, 60, 80, 100, 120), at=(0.42, 0.62, 3.30, 2.66))
    for k, (name, ask, got, se) in enumerate(ROWS):
        m = 0.26 + 0.48 * k
        for d, v, fill in ((-0.085, ask, tint("accent", 0.75)), (0.085, got, "accent")):
            (a, y0), (b, y1) = f(m + d - 0.07, 0), f(m + d + 0.07, v)
            box(c, a, b, y0, y1, fill, width=0.8)
        x = f(m + 0.085, 0)[0]
        lo, hi = f(0, got - 1.96 * se)[1], f(0, got + 1.96 * se)[1]
        c.segment((x, lo), (x, hi), color="ink", width=1.4)
        for y in (lo, hi):
            c.segment((x - 0.05, y), (x + 0.05, y), color="ink", width=1.4)
        words(c, f(m - 0.085, 0)[0], f(0, ask)[1] + 0.10, f"{ask:.0f}")
        words(c, x, hi + 0.11, f"{got}")
        words(c, f(m, 0)[0], 0.44, *name)
    for y, fill, name in ((2.05, tint("accent", 0.75), ("what the", "warming asks for")), (1.52, "accent", ("measured, with a", "95 percent", "interval"))):
        box(c, 3.52, 3.68, y - 0.08, y + 0.08, fill, width=0.7)
        words(c, 3.71, y, *name, pos="right")
