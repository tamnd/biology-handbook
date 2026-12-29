"""F5, Chapter 15, fig:f5-15-four-patterns (02-residuals-with-a-pattern.md). Four residual plots with made-up numbers: a
level band, a slope, a bowl and a fan."""

import random

from _f5_15 import CODE, half, w, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

HIGH = 1.75
CASES = [(lambda x, e: 0.42 * e, "level band"), (lambda x, e: 0.7 * (1 - 2 * x) + 0.22 * e, "slope"),
         (lambda x, e: 3.6 * (x - 0.5) ** 2 - 0.3 + 0.2 * e, "bowl"), (lambda x, e: (0.08 + 0.82 * x) * e, "fan")]


@figure("f5-15-four-patterns", size=(w(1), HIGH), panels=4, cols=4,
        alt="Four small residual plots with a zero line and 25 dots each: a level band, a band that falls, a bowl that"
            " is high at both ends, and dots that spread wider to the right.")
def patterns(cs):
    draw = random.Random(4)
    for c, (rule, name) in zip(cs, CASES):
        half(c, HIGH, cols=4)
        x0, y0, x1, y1 = box = (0.2, 0.12, 1.08, 1.12)
        f = ph.Frame(c, (0, 1), (-1, 1), box=box)
        c.segment((x0, y0), (x0, y1 + 0.08), width=0.6, arrow="->")
        c.segment((x0, (y0 + y1) / 2), (x1 + 0.03, (y0 + y1) / 2), color="accent", width=0.9)
        words(c, x0 - 0.08, (y0 + y1) / 2, "0")
        # 25 numbers spread over the band from -1 to 1, in an order of chance, so that no gap opens by accident
        noise = [-1 + 2 * (k + 0.5) / 25 for k in range(25)]
        draw.shuffle(noise)
        for k, e in enumerate(noise):
            x = 0.05 + 0.9 * k / 24
            c.point(f(x, rule(x, e)), r=1.2)
        c.caption = name
