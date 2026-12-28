"""A1, Chapter 15, fig:a1-15-green-worm (section 1). A worm with algae between its cells, and young worms with and without algae."""

import numpy as np

from _a1_15 import ALGA, CLEAR, CODE, greenworm, lead, lines, oval, rect, say, sun, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55


@figure("a1-15-green-worm", size=(W, H), aspect="equal",
        alt="Above: a cut through a piece of the body wall, with pale cells and round green algae between them, light from above, an arrow from the algae to the cells for sugars and"
            " an arrow back for waste with nitrogen. Below: a row of young worms with algae that turn green in 15 days, and a row without algae that shrink and die by day 20.")
def worm(c):
    c.view(0, W, 0, H)
    # the whole worm
    greenworm(c, 0.88, 2.62, 1.45, dots=230, wide=0.24, r=0.011)
    say(c, 0.88, 2.24, "the worm, 4 mm")
    c.rounded_rect(1.14, 2.52, 1.34, 2.72, 0.01, fill=None, color="ink", width=0.9)
    # the cut
    x0, x1, y0, y1 = 2.0, 4.0, 2.0, 3.0
    for a, b in (((1.34, 2.72), (x0, y1)), ((1.34, 2.52), (x0, y0))):
        c.segment(a, b, color="muted", width=0.6)
    rect(c, x0, y0, x1, y1, fill=tint("water", 0.90), color="ink", width=0.8)
    n = 8
    wide = (x1 - x0) / n
    for k in range(n):
        c.rounded_rect(x0 + k * wide + 0.01, y1 - 0.17, x0 + (k + 1) * wide - 0.01, y1 - 0.01, 0.03, fill=tint("membrane", 0.70), color="ink", width=0.6)
        for q in np.linspace(0.05, wide - 0.05, 4):
            c.segment((x0 + k * wide + q, y1), (x0 + k * wide + q, y1 + 0.06), color="ink", width=0.5)
    for j, y in enumerate((2.68, 2.41, 2.14)):
        cells, algae = [2.28 + 0.38 * k for k in range(5)], [2.09 + 0.38 * k for k in range(5)]
        if j % 2:
            cells, algae = [2.47 + 0.38 * k for k in range(4)], [2.28 + 0.38 * k for k in range(5)]
        for x in cells:
            c.polygon(oval(x, y, 0.115, 0.10), fill="white", color="muted", width=0.7)
            c.circle((x + 0.01, y), 0.028, fill="muted", color=None, n=14)
        for k, x in enumerate(algae):
            c.circle((x, y + 0.02 * (-1) ** k), 0.062, fill=ALGA, color="ink", width=0.5, n=24)
    sun(c, 2.28, 3.38)
    for x in (2.55, 2.95, 3.35):
        c.path([(x, 3.40), (x + 0.12, 3.12)], color="ink", width=1.0, arrow="->")
    say(c, 3.62, 3.36, "light", pos="right")
    lines(c, 4.12, 2.86, ["algae give", "sugars and", "other food"], pos="right")
    lead(c, (4.10, 2.50), (3.85, 2.43))
    lines(c, 4.12, 2.30, ["cells give waste", "with nitrogen"], pos="right")
    lead(c, (4.10, 2.22), (3.90, 2.17))
    # the young
    for x, t in ((2.02, "hatched"), (3.02, "5 days"), (4.02, "15 days"), (4.86, "20 days")):
        say(c, x, 1.66, t)
    c.segment((0.1, 1.52), (W - 0.05, 1.52), color="muted", width=0.5)
    lines(c, 0.1, 1.24, ["young that get", "algae"], pos="right")
    lines(c, 0.1, 0.52, ["young without", "algae"], pos="right")
    greenworm(c, 2.02, 1.16, 0.42, dots=0, wide=0.30)
    greenworm(c, 3.02, 1.16, 0.55, dots=16, wide=0.28, r=0.026)
    greenworm(c, 4.02, 1.16, 0.80, dots=95, wide=0.27, r=0.018)
    greenworm(c, 2.02, 0.44, 0.42, dots=0, wide=0.30)
    greenworm(c, 3.02, 0.44, 0.36, dots=0, wide=0.30)
    greenworm(c, 4.02, 0.44, 0.26, dots=0, wide=0.30)
    for m in (-1, 1):
        c.segment((4.86 - 0.09, 0.44 - 0.09 * m), (4.86 + 0.09, 0.44 + 0.09 * m), color="ink", width=1.6)
    say(c, 4.86, 1.16, "green")
    say(c, 4.86, 0.18, "all dead")
    for y in (1.16, 0.44):
        for a, b in ((2.34, 2.62), (3.42, 3.52) if y > 1 else (3.32, 3.72)):
            c.path([(a, y), (b, y)], color="muted", width=0.9, arrow="->")
