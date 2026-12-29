"""G2, Chapter 13, fig:g2-13-gel-and-ruler (section 2). (a) Food dyes in a gel of agar at home. (b) Pieces of lambda DNA in a gel as a ruler for an unknown piece."""

import math

import numpy as np

from _g2_13 import GEL, inch, lane, lead, rows, say, slab, way
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint

SETS = ("pbr322",)
LONG = 1.62


@figure("g2-13-gel-and-ruler", size=(5.29, 3.0), panels=2, cols=2, share=False,
        alt="Panel a: a shallow box seen from the side, filled with a weak solution of baking soda. A block of gel lies in it with three spots of dye that have moved from a well towards the plus side, orange first, then red, then blue. Three small batteries "
            "in a row are joined to a rod at each end. Panel b: a gel with one lane of six bands, a second lane with one band, and beside it a curve on which longer pieces lie nearer to the wells, with one point for each of the six bands. "
            "A dashed line goes from the single band to the curve and down to a question mark between 2,000 and 10,000.")
def gel(a, b):
    w, h = 2.56, 2.55
    inch(a, w, h)
    x0, x1, y0, y1 = 0.14, 2.42, 0.42, 1.10
    a.path([(x0, y0), (x1, y0), (x1, 0.92), (x0, 0.92)], closed=True, fill=tint("water", 0.84), color=None, layer=BACK)
    a.path([(x0, 0.92), (x1, 0.92)], color="water", width=0.8, layer=BACK)
    a.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=1.2)
    a.path([(0.52, y0 + 0.01), (2.04, y0 + 0.01), (2.04, 0.80), (0.72, 0.80), (0.72, 0.60), (0.64, 0.60), (0.64, 0.80), (0.52, 0.80)], closed=True, fill=tint("muted", 0.72), color="muted", width=0.8, layer=FILL)
    for x, col in ((1.72, "series2"), (1.42, "series5"), (1.08, "series1")):
        a.path([(x - 0.045, 0.60), (x + 0.045, 0.60), (x + 0.045, 0.78), (x - 0.045, 0.78)], closed=True, fill=col, color=None, layer=MAIN)
    a.arrow((0.92, 0.51), (1.92, 0.51), color="ink", width=1.0)
    for x in (0.30, 2.26):
        a.segment((x, 0.50), (x, 1.30), color="ink", width=3.0, layer=MAIN)
    for k in range(3):
        u = 0.80 + 0.34 * k
        a.rounded_rect(u, 1.62, u + 0.28, 2.08, 0.03, fill=tint("muted", 0.55), color="ink", width=0.9)
        a.rounded_rect(u + 0.04, 2.08, u + 0.10, 2.13, 0.01, fill="ink", color="ink", width=0.5)
        a.rounded_rect(u + 0.18, 2.08, u + 0.24, 2.13, 0.01, fill="ink", color="ink", width=0.5)
    a.path([(0.30, 1.30), (0.30, 2.13), (0.87, 2.13)], color="ink", width=0.9)
    a.path([(2.26, 1.30), (2.26, 2.13), (1.69, 2.13)], color="ink", width=0.9)
    for k in range(2):
        u = 0.80 + 0.34 * k
        a.spline([(u + 0.21, 2.12), (u + 0.31, 2.20), (u + 0.41, 2.12)], color="ink", width=0.9)
    a.label((0.17, 1.42), "-", pos="center")
    a.label((2.40, 1.42), "+", pos="center")
    say(a, 1.28, 2.40, "3 × 9 V")
    say(a, 1.28, 0.22, "gel of agar, with a well")
    a.caption = "dyes in agar, at home"

    inch(b, w, h)
    ladder_ = [int(r["length"]) for r in rows("pbr322", "extract", "lambda-pieces.csv")]
    seen = [n for n in ladder_ if n > 1000]
    assert len(ladder_) == 7 and len(seen) == 6
    top = 2.22
    slab(b, 0.06, 0.42, 0.78, top + 0.14, (0.25, 0.59), 0.22, top)
    lane(b, 0.25, top, 0.22, LONG, seen)
    lane(b, 0.59, top, 0.22, LONG, [4000], color="series2")
    # the ruler: distance down, length to the right on a scale in doublings
    gx0, gx1, gy = 1.06, 2.40, 0.42
    xx = lambda n: gx0 + 0.04 + (math.log10(n) - 3.2) / (4.45 - 3.2) * (gx1 - gx0 - 0.08)
    yy = lambda n: top - way(n, LONG)
    b.arrow((gx0, top + 0.12), (gx0, gy), color="ink", width=0.9)
    b.arrow((gx0, gy + 0.02), (gx1 + 0.06, gy + 0.02), color="ink", width=0.9)
    grid = np.geomspace(1750, 26000, 60)
    b.path([(xx(n), yy(n)) for n in grid], color="muted", width=1.2)
    for n in seen:
        b.circle((xx(n), yy(n)), 0.038, fill="ink", color=None, layer=MARK)
    b.path([(0.71, yy(4000)), (xx(4000), yy(4000)), (xx(4000), gy + 0.02)], color="series2", width=1.0, dash="dashed", layer=MAIN)
    for n, word in ((2000, "2,000"), (4000, "4,000"), (10000, "10,000")):
        b.segment((xx(n), gy + 0.02), (xx(n), gy - 0.02), color="ink", width=0.7)
        if n != 4000:
            b.label((xx(n), gy - 0.03), word, pos="below", tick=True, math=False)
        else:
            say(b, xx(n), gy - 0.12, "?", color="series2")
    say(b, 1.74, 0.08, "length in letters")
    say(b, 1.76, 2.36, "a ruler of six pieces")
    b.caption = "lambda DNA as a ruler"
