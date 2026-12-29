"""F5, Chapter 6, fig:f5-06-opening-plate. Two yeast cells of opposite kinds: one gives off a scent, the other has
caught it in the cups on its skin and begins to grow towards the source. A drawing, not to scale."""

import math
import random

from _f5_06 import CODE, cup, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Drawing of two yeast cells. The right one gives off dots, thick near it and thin to the left. The left one "
       "has small cups on its skin; most cups on the side of the partner hold a dot. It has begun to grow a bump "
       "towards the partner.")
W, H = w(1), 2.75
LEFT, RIGHT = (1.25, 1.42), (4.35, 1.42)
REACH = 0.95          # inches, the distance over which the scent falls by a factor e


def left_r(a):
    a = (a + math.pi) % (2 * math.pi) - math.pi
    return 0.68 + 0.36 * math.exp(-(a / 0.42) ** 2)


def outline(at, r):
    return [(at[0] + r(t) * math.cos(t), at[1] + 0.92 * r(t) * math.sin(t)) for t in
            (2 * math.pi * i / 120 for i in range(120))]


@figure("f5-06-opening-plate", size=(W, H), alt=ALT)
def plate(c):
    c.view(0, W, 0, H)
    r2 = lambda t: 0.72 + 0.02 * math.sin(2 * t)  # noqa: E731
    for at, r in ((LEFT, left_r), (RIGHT, r2)):
        c.spline(outline(at, r), closed=True, width=1.6, fill=tint("wall", 0.75))
        c.spline(outline(at, lambda t, r=r: r(t) - 0.06), closed=True, width=0.7, fill=tint("wall", 0.9))
    for x, y in ((LEFT[0] - 0.12, LEFT[1] - 0.12), (RIGHT[0] + 0.14, RIGHT[1] - 0.12)):
        c.circle((x, y), 0.24, color="dna", width=0.8, fill=tint("dna", 0.82))
    for x, y in ((LEFT[0] - 0.22, LEFT[1] + 0.32), (RIGHT[0] - 0.12, RIGHT[1] + 0.33)):
        c.circle((x, y), 0.17, color="water", width=0.8, fill=tint("water", 0.85))
    angles = [-168, -140, -112, -84, -58, -36, -14, 8, 30, 52, 78, 106, 134, 162]
    held = {-58, -36, -14, 8, 30, 52, 106}
    mouths = []
    for a in angles:
        t = math.radians(a)
        d = 0.01
        p, q = ((LEFT[0] + left_r(s) * math.cos(s), LEFT[1] + 0.92 * left_r(s) * math.sin(s)) for s in (t - d, t + d))
        x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        out = math.degrees(math.atan2(-(q[0] - p[0]), q[1] - p[1]))
        cup(c, x, y, out, s=0.055, full=a in held, width=1.0)
        mouths.append((x + 0.09 * math.cos(math.radians(out)), y + 0.09 * math.sin(math.radians(out))))
    rnd = random.Random(8)
    dots, tries = [], 0
    while tries < 9000 and len(dots) < 125:
        tries += 1
        x, y = rnd.uniform(0.06, W - 0.06), rnd.uniform(0.42, H - 0.06)
        far = math.hypot(x - RIGHT[0], (y - RIGHT[1]) / 0.92) - 0.72
        gl = math.atan2((y - LEFT[1]) / 0.92, x - LEFT[0])
        near = math.hypot(x - LEFT[0], (y - LEFT[1]) / 0.92) - left_r(gl)
        if far < 0.07 or near < 0.07 or rnd.random() > math.exp(-far / REACH):
            continue
        if any(math.hypot(x - u, y - v) < 0.085 for u, v in dots) or any(math.hypot(x - u, y - v) < 0.13 for u, v in mouths):
            continue
        dots.append((x, y))
    for p in dots:
        c.point(p, color="accent", r=1.7)
    c.text((LEFT[0], 0.2), "\\strut kind \\textit{a}")
    c.text((RIGHT[0], 0.2), "\\strut kind \\textit{alpha}")
