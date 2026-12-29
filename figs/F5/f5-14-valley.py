"""F5, Chapter 14, fig:f5-14-valley (06-the-valley-of-fits.md). The pairs of half point and top speed that the data
cannot throw out: for all seven tubes, for the three thinnest and for the two thinnest."""

import math

from _f5_14 import CODE, SIGMA2, axes, best_top, fit, sheet, tubes, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.75)
KS, VS = (0, 60), (20, 80)


def band(s, v):
    """The lower and the upper edge of the pairs whose misfit is at most 5.99 times the variance above the lowest."""
    limit = best_top(s, v, fit(s, v)[1])[1] + 5.99 * SIGMA2
    low, high = [], []
    for i in range(1, 2401):
        k = 60 * i / 2400
        top, m = best_top(s, v, k)
        if m > limit:
            continue
        d = math.sqrt((limit - m) / sum((q / (k + q)) ** 2 for q in s))
        low.append((k, top - d))
        high.append((k, top + d))
    return low, high


@figure("f5-14-valley", size=SIZE,
        alt="Two maps of half point and top speed. For all seven tubes a small slanted oval round a dot. For the three"
            " thinnest tubes a long narrow band that rises to the right, and a dashed band for the two thinnest that"
            " goes on to the edge of the map.")
def valley(c):
    sheet(c, *SIZE)
    s, v = tubes()
    for x, name, n in ((0.0, "(a)", 7), (2.72, "(b)", 3)):
        words(c, x, 2.5, name, pos="right")
        f = axes(c, KS, VS, (x + 0.42, 0.48, x + 2.3, 2.1), [(q, str(q)) for q in (0, 20, 40, 60)],
                 [(q, str(q)) for q in (20, 40, 60, 80)], "half point (mmol/L)", "top speed", drop=0.33)
        if n == 3:
            low, high = band(s[:2], v[:2])
            inside = [p for p in high if p[1] <= 80]
            c.path([f(*p) for p in inside], width=0.9, dash="dashed")
            c.path([f(*high[0]), f(*low[0])], width=0.9, dash="dashed")
            c.path([f(*p) for p in low if p[1] <= 80], width=0.9, dash="dashed")
        low, high = band(s[:n], v[:n])
        ring = [f(*p) for p in low + high[::-1]]
        c.polygon(ring, fill=tint("accent", 0.65), color="accent", width=1.0, layer=FILL)
        top, half = fit(s[:n], v[:n])
        c.point(f(half, top), r=1.9)
