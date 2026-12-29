"""F5, Chapter 14, fig:f5-14-fit-loop (01-seven-tubes-of-sugar.md). The four steps of mech:f5-14-fit-loop for the
seven tubes of 1913, from the guess (36, 10) to the best curve."""

import math

from _f5_14 import CODE, axes, fit, rate, tubes, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

PANELS = 4           # one panel for each step of mech:f5-14-fit-loop
GUESS = (36, 10)
NAMES = ["guess and draw", "measure the gaps", "square and add", "change, until it is smallest"]


@figure("f5-14-fit-loop", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Four copies of a graph with seven dots. A dashed curve misses them, bars mark the gaps, squares stand on"
            " the bars, and in the last a new curve runs through the dots with tiny squares.")
def loop(cs):
    s, v = tubes()
    best = fit(s, v)
    for k, (c, name) in enumerate(zip(cs, NAMES)):
        c.view(0, 2.55, 0, 1.6)
        f = axes(c, (4, 450), (4, 40), (0.32, 0.3, 2.45, 1.36), [(q, str(q)) for q in (5, 20, 100, 400)],
                 [(q, str(q)) for q in (10, 20, 30, 40)], "sugar (mmol/L)", "rate", fx=math.log10)
        pair = GUESS if k < 3 else best
        xs = [4 * (450 / 4) ** (i / 80) for i in range(81)]
        c.path([f(x, rate(x, *pair)) for x in xs], color="accent", width=1.2, dash="dashed" if k < 3 else "solid")
        for a, b in zip(s, v):
            p, q = f(a, b), f(a, rate(a, *pair))
            size = abs(p[1] - q[1])
            if k >= 2:
                left = 1 if a < 300 else -1
                c.polygon([p, q, (q[0] + left * size, q[1]), (p[0] + left * size, p[1])], fill=tint("accent", 0.6),
                          color="ink", width=0.4, layer=FILL)
            elif k == 1:
                c.segment(p, q, width=1.5)
        for a, b in zip(s, v):
            c.point(f(a, b), r=1.15)
        c.caption = name
