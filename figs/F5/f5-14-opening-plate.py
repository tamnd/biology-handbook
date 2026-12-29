"""F5, Chapter 14, fig:f5-14-opening-plate (index.md). Seven tubes with more and more sugar and the same enzyme, a
drawing, and the seven rates of 1913 against the sugar."""

import math
import random

from _f5_14 import CODE, axes, sheet, tubes, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.75)
DOTS = (3, 5, 9, 15, 25, 40, 62)       # sugar in the drawing: more in each tube, not to scale
STEP, HALF, LOW, HIGH = 0.335, 0.125, 0.62, 1.78


def tube(c, x, n, rng):
    glass = [(x - HALF, 2.12), (x - HALF, LOW + HALF)]
    bottom = [(x + HALF * math.cos(a), LOW + HALF + HALF * math.sin(a))
              for a in (math.pi + math.pi * k / 24 for k in range(25))]
    c.polygon([(x - HALF, HIGH)] + bottom + [(x + HALF, HIGH)], fill=tint("ink", 0.93), color=None, layer=FILL)
    c.path(glass + bottom + [(x + HALF, 2.12)], width=0.8)
    c.segment((x - HALF, HIGH), (x + HALF, HIGH), color="muted", width=0.5)
    c.path([(x - HALF - 0.025, 2.12), (x + HALF + 0.025, 2.12)], width=1.3)
    placed = []

    def free(r, gap):
        for _ in range(20000):
            p = (x + rng.uniform(-HALF + r + 0.012, HALF - r - 0.012), rng.uniform(LOW + 0.05, HIGH - r - 0.02))
            low = LOW + HALF - math.sqrt(max(0.0, (HALF - r - 0.012) ** 2 - (p[0] - x) ** 2))
            if p[1] > low and all(math.dist(p, q) > r + s + gap for q, s in placed):
                placed.append((p, r))
                return p
        raise ValueError("no room in the tube")

    for k in range(3):
        for _ in range(500):
            p = free(0.033, 0.02)
            if LOW + 0.08 + 0.36 * k < p[1] < LOW + 0.36 + 0.36 * k:
                break
            placed.pop()
        c.circle(p, 0.033, color="accent", width=1.0, fill="white")
    for _ in range(n):
        c.circle(free(0.0145, 0.003), 0.0145, color=None, fill="ink")


@figure("f5-14-opening-plate", size=SIZE,
        alt="Seven glass tubes in a wooden rack, each with three rings for the enzyme and with more and more dots of"
            " sugar, and a graph with seven dots that climb steeply and then level off at 36.")
def plate(c):
    sheet(c, *SIZE)
    rng = random.Random(1913)
    xs = [0.28 + STEP * k for k in range(7)]
    wood = tint("accent", 0.72)
    for x, n in zip(xs, DOTS):
        tube(c, x, n, rng)
    for y0, y1 in ((0.42, 0.56), (1.86, 1.98)):
        c.polygon([(0.04, y0), (xs[-1] + 0.24, y0), (xs[-1] + 0.24, y1), (0.04, y1)], fill=wood, color="ink",
                  width=0.6)
    for x0 in (0.04, xs[-1] + 0.18):
        c.polygon([(x0, 0.42), (x0 + 0.06, 0.42), (x0 + 0.06, 1.98), (x0, 1.98)], fill=wood, color="ink", width=0.6)
    c.circle((0.1, 0.2), 0.0145, color=None, fill="ink")
    words(c, 0.16, 0.2, "sugar", pos="right")
    c.circle((1.12, 0.2), 0.033, color="accent", width=1.0, fill="white")
    words(c, 1.2, 0.2, "enzyme", pos="right")
    f = axes(c, (0, 350), (0, 40), (3.12, 0.5, 4.85, 2.1), [(0, "0"), (100, "100"), (200, "200"), (300, "300")],
             [(q, str(q)) for q in (0, 10, 20, 30, 40)], "sugar (mmol/L)", "millidegrees per minute")
    for p in zip(*tubes()):
        c.point(f(*p), r=1.9)
    words(c, *f(352, 36.4), "?", pos="right")
