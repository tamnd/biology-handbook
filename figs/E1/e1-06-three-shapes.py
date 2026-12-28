"""E1, Chapter 6, fig:e1-06-three-shapes (04-three-shapes-of-selection.md). Fitness against a trait, and the trait before
and after selection, for three shapes. Calculated for an example."""

import math

from _e1_06 import CODE, WARM, bell, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SHAPES = [
    ("directional", lambda x: 0.05 + 0.9 / (1 + math.exp(-2.2 * (x - 0.6)))),
    ("stabilising", lambda x: 0.05 + 0.9 * bell(x, 0, 0.8)),
    ("disruptive", lambda x: 0.95 - 0.88 * bell(x, 0, 0.9)),
]
N = 90


@figure("e1-06-three-shapes", size=(w(1), 7.4 / 2.54), aspect="equal",
        alt="Three columns. Left, directional: the fitness curve climbs from left to right; the hill after selection"
            " lies to the right of the hill before. Middle, stabilising: the fitness curve is a hill; the trait after"
            " selection has the same middle and is narrower. Right, disruptive: the fitness curve is a valley with two"
            " high ends; the trait after selection has two humps, with few values in the middle.")
def three_shapes(c):
    sheet(c, 13.4, 7.4)
    for k, (name, fit) in enumerate(SHAPES):
        x0 = 0.35 + 4.45 * k
        x1 = x0 + 3.75
        xs = [-3 + 6 * i / N for i in range(N + 1)]

        def at(x, v, y0, h):
            return (x0 + (x1 - x0) * (x + 3) / 6, y0 + h * v)

        words(c, (x0 + x1) / 2, 7.1, name)
        for y0, h, up in ((4.3, 1.9, "fitness"), (0.85, 2.3, "how common")):
            c.arrow((x0, y0), (x1 + 0.12, y0), width=0.9)
            c.arrow((x0, y0), (x0, y0 + h + 0.15), width=0.9)
            if k == 0:
                words(c, x0 - 0.1, y0 + h + 0.42, up, pos="right")
        c.path([at(x, fit(x), 4.3, 1.9) for x in xs], color="accent", width=1.5)
        after = [at(x, bell(x) * fit(x), 0.85, 2.2) for x in xs]
        c.path([at(-3, 0, 0.85, 1), *after, at(3, 0, 0.85, 1)], color=None, fill=WARM, closed=True)
        c.path(after, color="accent", width=1.1)
        c.path([at(x, bell(x), 0.85, 2.2) for x in xs], color="ink", width=1.0, dash="dashed")
        words(c, (x0 + x1) / 2, 0.4, "value of the trait")
