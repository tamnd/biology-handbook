"""F5, Chapter 14, fig:f5-14-straight-line (03-the-old-straight-line-plot.md). The seven tubes turned over, and the half
points of 10,000 made-up experiments by both methods."""

import math
import random

from _f5_14 import CODE, SIGMA2, axes, fit, rate, sheet, tubes, turned, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.5)
TRUE = (39.11, 17.89)
RUNS, WIDE = 10000, 0.5


def heaps(s):
    """How many of the half points fall in each class of 0.5, for the curve and for the line."""
    rng = random.Random(1913)
    out = [{}, {}]
    for _ in range(RUNS):
        v = [rate(q, *TRUE) + rng.gauss(0, math.sqrt(SIGMA2)) for q in s]
        for heap, half in zip(out, (fit(s, v, 8, 40, 12)[1], turned(s, v)[1])):
            k = math.floor(half / WIDE)
            heap[k] = heap.get(k, 0) + 1
    return out


@figure("f5-14-straight-line", size=SIZE,
        alt="Panel a: one over the rate against one over the sugar, six dots near a line and one far at the right with"
            " an open circle above and below, and two dashed lines. Panel b: a high narrow hump for the curve from 16"
            " to 20 and a low wide one for the line from 14 to 24.")
def straight(c):
    sheet(c, *SIZE)
    s, v = tubes()
    words(c, 0.0, 2.26, "(a)", pos="right")
    words(c, 2.72, 2.26, "(b)", pos="right")
    f = axes(c, (0, 0.21), (0, 0.14), (0.5, 0.48, 2.35, 1.85), [(q, str(q)) for q in (0, 0.1, 0.2)],
             [(q, str(q)) for q in (0, 0.05, 0.1)], "one over sugar (L/mmol)", "one over rate", drop=0.33)
    slow = math.sqrt(SIGMA2)
    for change, dash in ((0, "solid"), (-slow, "dashed"), (slow, "dashed")):
        top, half = turned(s, [v[0] + change] + v[1:])
        c.path([f(x, 1 / top + half / top * x) for x in (0, 0.205)], color="accent" if not change else "muted",
               width=1.2 if not change else 0.9, dash=dash)
        if change:
            c.point(f(1 / s[0], 1 / (v[0] + change)), hollow=True, r=1.9)
    for a, b in zip(s, v):
        c.point(f(1 / a, 1 / b), r=1.7)
    g = axes(c, (11, 27), (0, 0.42), (3.2, 0.48, 5.0, 1.85), [(q, str(q)) for q in (12, 16, 20, 24)],
             [(q, str(q)) for q in (0, 0.2, 0.4)], "half point (mmol/L)", "share for each mmol/L", drop=0.33)
    for heap, dash, color in zip(heaps(s), ("solid", "dashed"), ("accent", "ink")):
        ks = [k for k in range(22, 54)]
        steps = [g(ks[0] * WIDE, 0)]
        for k in ks:
            y = heap.get(k, 0) / RUNS / WIDE
            steps += [g(k * WIDE, y), g((k + 1) * WIDE, y)]
        steps.append(g((ks[-1] + 1) * WIDE, 0))
        if color == "accent":
            c.polygon(steps, fill=tint("accent", 0.85), color=None, layer=FILL)
        c.path(steps, color=color, width=1.0, dash=dash)
    words(c, *g(19.6, 0.33), "curve", pos="right", color="accent")
    words(c, *g(21.6, 0.13), "straight line", pos="right")
    c.polygon([(g(17.9, 0)[0] + dx, 0.48 - dy) for dx, dy in ((0, 0.03), (0.04, 0.1), (-0.04, 0.1))], fill="ink",
              color=None)
