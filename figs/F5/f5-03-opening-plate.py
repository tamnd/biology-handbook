"""F5, Chapter 3, fig:f5-03-opening-plate. A cup of coffee, a nest of the Japanese quail and an egret on a rice field,
each with the curve of one rule. The curves are drawings and not measurements."""

import math
import random

from _f5_03 import CODE, Plot, cup, egret, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Three small drawings in a row, each with a graph under it. Left, a cup of coffee, with a curve that falls toward"
       " zero. Middle, a nest with six speckled eggs, with a curve that falls toward a dashed line. Right, a white egret"
       " in shallow water between young rice plants, with a curve that rises toward a dashed line.")

COLS = (0.86, 2.5, 4.3)                       # the middle of each column in inches


def egg(c, x, y, a, b, tilt, rnd):
    """A speckled egg: half length a, half width b."""
    t = math.radians(tilt)

    def p(u, v):
        return x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)

    ring = [p(a * math.cos(k), b * math.sin(k) * (1 - 0.16 * math.cos(k)))
            for k in (2 * math.pi * i / 60 for i in range(60))]
    c.path(ring, closed=True, width=0.9, fill=tint("ink", 0.97))
    for _ in range(15):
        r, k = 0.82 * math.sqrt(rnd.random()), 2 * math.pi * rnd.random()
        u, v = a * r * math.cos(k), b * r * math.sin(k)
        d = rnd.uniform(0.008, 0.02)
        c.circle(p(u, v), d, n=12, color=None, fill="ink")


def nest(c, x, y):
    """A shallow bowl of dry grass with six eggs, three behind and three in front."""
    rnd = random.Random(7)

    def oval(a, b, dy=0.0):
        return [(x + a * math.cos(2 * math.pi * i / 80), y + dy + b * math.sin(2 * math.pi * i / 80)) for i in range(81)]

    c.path(oval(0.74, 0.39), closed=True, width=0.6, color="muted", fill=tint("ink", 0.82))
    for i in range(150):                       # blades of grass on the ring
        k = 2 * math.pi * rnd.random()
        r = rnd.uniform(0.8, 1.0)
        q = k + math.pi / 2 + rnd.uniform(-0.5, 0.5)
        cx, cy, d = x + 0.74 * r * math.cos(k), y + 0.39 * r * math.sin(k), rnd.uniform(0.08, 0.17)
        c.segment((cx - d * math.cos(q), cy - 0.55 * d * math.sin(q)), (cx + d * math.cos(q), cy + 0.55 * d * math.sin(q)),
                  color="ink" if i % 3 else "muted", width=0.5)
    c.path(oval(0.6, 0.29), closed=True, width=0.5, color="muted", fill=tint("ink", 0.7))
    for dx, dy, tilt in ((-0.33, 0.1, 20), (0.0, 0.14, 0), (0.33, 0.1, -20), (-0.35, -0.09, -12), (0.0, -0.12, 4),
                         (0.35, -0.09, 14)):
        egg(c, x + dx, y + dy, 0.19, 0.14, tilt, rnd)


def rice(c, x, y, h, seed):
    """A young rice plant: narrow blades from one place in the water."""
    rnd = random.Random(seed)
    for i in range(7):
        lean = -0.5 + i / 6 + rnd.uniform(-0.05, 0.05)
        top = h * rnd.uniform(0.8, 1.05) * (1 - 0.45 * abs(lean))
        c.spline([(x + 0.03 * lean, y), (x + 0.22 * lean * h / 0.5, y + 0.6 * top), (x + 0.62 * lean * h / 0.5, y + top)],
                 width=0.8, color="ink")


def field(c, x, y):
    for i, (a, b) in enumerate(((-0.78, 0.8), (-0.6, 0.42), (-0.1, 0.72), (-0.74, 0.1))):
        yy = y + (0.0, -0.07, -0.14, 0.09)[i]
        c.segment((x + a, yy), (x + b, yy), color="muted", width=0.6)
    rice(c, x - 0.56, y + 0.03, 0.48, 1)
    rice(c, x + 0.54, y + 0.05, 0.5, 2)
    rice(c, x - 0.3, y + 0.13, 0.34, 5)
    egret(c, x + 0.03, y - 0.03, 1.12, width=1.1)


@figure("f5-03-opening-plate", size=(w(1), 3.1), alt=ALT)
def opening(c):
    c.view(0, 5.17, 0, 2.98)
    cup(c, COLS[0], 1.78, 0.78)
    nest(c, COLS[1], 2.12)
    field(c, COLS[2], 1.74)
    names = (("caffeine in the blood", ""), ("warmth of the eggs", "the air"), ("birds on the field", "at rest"))
    for x, (name, rest) in zip(COLS, names):
        g = Plot(c, (x - 0.68, x + 0.68, 0.24, 1.08), (0, 5), (0, 1.1))
        c.path([(x - 0.68, 0.24), (x + 0.76, 0.24)], width=0.6, arrow="->")
        c.path([(x - 0.68, 0.24), (x - 0.68, 1.18)], width=0.6, arrow="->")
        c.text((x, 1.36), "\\strut " + name)
        c.text((x, 0.1), "\\strut time")
        if x == COLS[0]:
            g.draw(lambda t: math.exp(-0.8 * t), 0, 5, color="accent")
        elif x == COLS[1]:
            g.level(0.32)
            g.draw(lambda t: 0.32 + 0.68 * math.exp(-0.9 * t), 0, 5, color="accent")
            c.text(g.at(3.6, 0.16), "\\strut " + rest, color="mutedtext")
        else:
            g.level(0.9)
            g.draw(lambda t: 0.9 * (1 - math.exp(-0.8 * t)), 0, 5, color="accent")
            c.text(g.at(3.6, 0.62), "\\strut " + rest, color="mutedtext")
