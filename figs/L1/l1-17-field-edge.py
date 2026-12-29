"""L1, Chapter 17, fig:l1-17-field-edge. The three plans of the trial at Hillesden as fields seen from above, and the
yield of the outer 9 metres for each 100 of the middle (Pywell and co-workers, 2015)."""

import math
import random

from _l1_17 import CODE, bars, box, tint, w, words  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.25
SIDE, Y0 = 0.98, 0.72
T3 = 0.03                                  # one edge: 3 percent of the area
T8 = 0.03                                  # two edges and a corner: 8 percent of the area
LEG = math.sqrt(2 * (0.08 - (2 * T8 - T8 ** 2)))
FLOWERS = tint("plastid", 0.05)
CROP = tint("membrane", 0.72)
YIELD = [("wheat", 90, tint("membrane", 0.35), "ink"), ("beans", 74, tint("membrane", 0.35), "ink"), ("oilseed rape", 62, tint("membrane", 0.35), "ink")]


def field(c, x, strips):
    s = SIDE
    box(c, x, x + s, Y0, Y0 + s, CROP, edge=None)
    for k in range(1, 14):
        c.segment((x + s * k / 14, Y0), (x + s * k / 14, Y0 + s), color=tint("membrane", 0.35), width=0.5)
    for part in strips:
        c.polygon([(x + s * a, Y0 + s * b) for a, b in part], fill=FLOWERS, color=None)
    box(c, x, x + s, Y0, Y0 + s, None, width=0.9)


@figure("l1-17-field-edge", size=(W, H), aspect="equal",
        alt="Left, three square fields from above: all crop, a strip of flowers along one edge, and strips along two edges and a corner. Right, bars of the yield of the outer 9 metres for"
            " each 100 in the middle: wheat 90, beans 74, oilseed rape 62, with a line at 100.")
def field_edge(c):
    c.view(0, W, 0, H)
    one = [[(0, 1 - T3), (1, 1 - T3), (1, 1), (0, 1)]]
    two = [[(0, 1 - T8), (1, 1 - T8), (1, 1), (0, 1)], [(0, 0), (T8, 0), (T8, 1), (0, 1)], [(1 - LEG, 0), (1, 0), (1, LEG)]]
    for k, (name, strips) in enumerate((("all crop", []), ("3 percent", one), ("8 percent", two))):
        x = 0.04 + 1.10 * k
        field(c, x, strips)
        words(c, x + SIDE / 2, Y0 - 0.16, name)
    box(c, 0.52, 0.66, 0.16, 0.30, FLOWERS, width=0.5)
    words(c, 0.69, 0.23, "flowers and grasses for wildlife", pos="right")
    f = bars(c, 3.66, 4.86, 1.62, YIELD, 100, thick=0.20, step=0.50, inside=True)
    x = f(100, 0)[0]
    c.segment((x, 0.36), (x, 1.80), color="ink", width=0.9, dash="dashed")
    words(c, x, 1.93, "middle 100")
