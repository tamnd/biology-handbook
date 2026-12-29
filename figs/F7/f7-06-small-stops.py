"""F7, Chapter 6, fig:f7-06-small-stops. A race with many small stops: two kinds of molecule after 25, 100 and 400 steps.

In each step a molecule moves one place on or rests. The curves are the exact chances (binomial), the balls are 40
molecules of each kind from a random draw with a fixed seed."""

import math

import numpy as np
from _f7_06 import BLUE, CODE, RED, inch, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.3
KINDS = ((BLUE, 0.5, "solid"), (RED, 0.4, "dashed"))
ROWS = (25, 100, 400)
X0, X1, TOP = 0.95, 5.0, 230.0


def chance(n, p):
    k = np.arange(n + 1)
    lg = np.array([math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) for i in k])
    return k, np.exp(lg + k * math.log(p) + (n - k) * math.log(1 - p))


@figure(
    "f7-06-small-stops",
    size=(W, H),
    alt=(
        "Three rows show how far two kinds of molecule have come after 25, 100 and 400 steps. After 25 steps the two hills of balls lie on each other. After 100 steps "
        "they still overlap by a part, with their middles at 50 and 40. After 400 steps the middles stand at 200 and 160, and the hills hardly touch. Each hill is four times further at 400 steps than at 100 and twice as wide."
    ))
def small_stops(c):
    inch(c, W, H)
    rng = np.random.default_rng(6)

    def at(v):
        return X0 + (X1 - X0) * v / TOP

    for r, n in enumerate(ROWS):
        y = 2.42 - 0.95 * r
        c.segment((X0, y), (X1, y), width=0.8)
        say(c, 0.0, y + 0.22, f"{n} steps", pos="right")
        for q, (col, p, dash) in enumerate(KINDS):
            k, w = chance(n, p)
            m, s = n * p, math.sqrt(n * p * (1 - p))
            keep = np.abs(k - m) < 3.4 * s
            tall = 0.62 * w[keep] / w.max()
            c.path([(at(a), y + b) for a, b in zip(k[keep], tall, strict=True)], color=col, width=1.3, dash=dash)
            for v in rng.binomial(n, p, 40):
                h = 0.03 + 0.55 * rng.random() * float(w[v] / w.max())
                if q == 0:
                    c.circle((at(v), y + h), 0.021, fill=tint(col, 0.35), color=col, width=0.5, layer=BACK)
                else:
                    c.circle((at(v), y + h), 0.021, fill="white", color=col, width=0.8, layer=BACK)
    y = 2.42 - 0.95 * 2
    for t in (0, 50, 100, 150, 200):
        c.segment((at(t), y), (at(t), y - 0.045), width=0.7)
        c.label((at(t), y - 0.05), f"{t}", pos="below", tick=True)
    say(c, (X0 + X1) / 2, y - 0.38, "places moved on")
    c.circle((3.0, 3.12), 0.03, fill=tint(BLUE, 0.35), color=BLUE, width=0.6)
    say(c, 3.08, 3.12, "moves in 5 of 10 steps", pos="right")
    c.circle((3.0, 2.9), 0.03, fill="white", color=RED, width=0.9)
    say(c, 3.08, 2.9, "moves in 4 of 10 steps", pos="right")
