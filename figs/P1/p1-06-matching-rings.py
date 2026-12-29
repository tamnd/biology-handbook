"""P1, Chapter 6, fig:p1-06-matching-rings (section 5). A living tree and an old beam share twelve years of rings."""

import numpy as np

from _p1_06 import WOOD, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
# made-up ring widths in millimetres; the first number is the ring of last year (year 1)
TREE = [2.1, 2.8, 1.9, 2.4, 3.0, 2.2, 2.6, 1.8, 2.5, 2.9, 2.0, 2.7, 2.3, 1.0, 0.8, 2.6, 0.9, 2.4, 3.1, 2.2]
SHARED = [2.3, 2.7, 1.8, 2.5, 2.4, 0.9, 0.7, 2.4, 0.8, 2.2, 2.8, 2.1]
BEAM = SHARED + [2.6, 1.9, 2.3, 2.9, 2.0, 2.5, 1.7, 2.4]
FIRST = 9
THIN = (14, 15, 17)


def bar(c, x1, y0, y1, widths, s):
    """A bar of wood whose youngest ring ends at x1; older rings lie further left. Returns the middle of each ring."""
    x = x1
    mids = []
    total = sum(widths) * s
    c.polygon([(x1 - total, y0), (x1, y0), (x1, y1), (x1 - total, y1)], fill=WOOD, color="ink", width=0.8)
    for v in widths:
        c.polygon([(x - 0.028, y0), (x, y0), (x, y1), (x - 0.028, y1)], fill=tint("ink", 0.30), color=None)
        mids.append(x - v * s / 2)
        x -= v * s
    return mids


@figure("p1-06-matching-rings", size=(W, H), aspect="equal",
        alt="Panel a: two bars of wood with rings, one above the other. The upper one, from a living tree, covers the years 1 to 20 before today. The lower one is an old beam with 20 rings. Dashed lines join three thin rings that appear in "
            "both, so the beam ends 9 years before today. Panel b: the ring widths of both as two lines on one axis of years. In the shared years they rise and fall together.")
def matching(c):
    c.view(0, W, 0, H)
    s = 0.066
    x1 = W - 0.12
    say(c, 0.0, 3.41, "(a)~the wood", pos="right")
    ta, tb = 2.72, 3.10
    ba, bb = 1.98, 2.36
    up = bar(c, x1, ta, tb, TREE, s)
    # move the beam until the thin rings of the years 14, 15 and 17 come nearest to each other
    low0 = np.cumsum([0] + BEAM)[:-1] * s + np.array(BEAM) * s / 2
    shift = np.mean([(x1 - up[t - 1]) - low0[t - FIRST] for t in THIN])
    low = bar(c, x1 - shift, ba, bb, BEAM, s)
    for t in THIN:
        c.segment((up[t - 1], ta - 0.02), (low[t - FIRST], bb + 0.02), color="ink", width=0.8, dash="dashed")
    say(c, x1 - sum(TREE) * s - 0.08, (ta + tb) / 2, "living tree", pos="left")
    say(c, x1 - shift + 0.10, (ba + bb) / 2, "old beam", pos="right")
    # (b)
    X0, X1 = 0.62, W - 0.12
    Y0, Y1 = 0.42, 1.42
    say(c, 0.0, 1.78, "(b)~ring width in millimetres", pos="right")
    fx = lambda t: X1 - t / 30 * (X1 - X0)
    fy = lambda v: Y0 + v / 3.5 * (Y1 - Y0)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=0.9)
    for v in (0, 1, 2, 3):
        c.segment((X0 - 0.04, fy(v)), (X0, fy(v)), color="ink", width=0.8)
        say(c, X0 - 0.07, fy(v), str(v), pos="left")
    for t in (0, 5, 10, 15, 20, 25, 30):
        c.segment((fx(t), Y0 - 0.04), (fx(t), Y0), color="ink", width=0.8)
        say(c, fx(t), Y0 - 0.13, str(t))
    c.path([(fx(t + 1), fy(v)) for t, v in enumerate(TREE)], color="series1", width=1.6)
    c.path([(fx(t + FIRST), fy(v)) for t, v in enumerate(BEAM)], color="series2", width=1.6, dash="dashed")
    say(c, (X0 + X1) / 2, 0.09, "years before today")
    say(c, fx(4), Y1 + 0.10, "living tree", color="series1")
    say(c, fx(25), Y1 + 0.10, "old beam", color="series2")
