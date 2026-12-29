"""P1, Chapter 10, fig:p1-10-two-flowers (01-inside-one-flower.md). A bean flower and a rice flower on one scale: 1 cm is 1 inch.

Sizes: standard 1 to 1.5 cm, wing about 2 cm, coiled keel about 1 cm (PROTA, Phaseolus vulgaris); spikelet of rice 7 to 11 mm
(PROTA, Oryza sativa), anther 2.33 mm (Ogami and co-workers, 2019)."""

import math

import numpy as np

from _p1_10 import CREAM, LEAF, PALE, YOUNG, curve, lead, line, loop, oval, pea_curl, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

KEEL = tint("series2", 0.55)

W, H = w(1), 3.15


def bean(c, x, y):
    q = put(x, y)
    # the standard, turned back, seen from the side and a little from the front
    c.polygon(q(loop([(0.02, 0.05), (-0.16, 0.42), (-0.22, 0.86), (0.02, 1.24), (0.42, 1.34), (0.78, 1.14), (0.86, 0.78), (0.62, 0.42), (0.26, 0.12)])), fill=CREAM, color="ink", width=1.1)
    for pts in ([(0.10, 0.16), (0.10, 0.65), (0.10, 1.12)], [(0.14, 0.16), (0.32, 0.62), (0.42, 1.18)], [(0.18, 0.16), (0.46, 0.55), (0.68, 0.98)]):
        c.spline(q(pts), color=tint("series2", 0.45), width=0.7)
    # the keel: a coil with the end of the style in its mouth
    k = pea_curl() * 0.98 + (0.95, 0.47)
    p = np.vstack([curve([(0.08, 0.06), (0.40, 0.08), tuple(k[0])], 24)[:-1], k])
    wide = np.interp(np.linspace(0, 1, len(p)), [0, 0.1, 0.35, 0.8, 1], [0.08, 0.15, 0.23, 0.17, 0.10])
    c.polygon(q(sh.tube(p, wide)), fill=KEEL, color="ink", width=1.0)
    e = p[-1]
    line(c, *q([p[-2], e + (0.05, 0.07), e + (0.00, 0.17), e + (-0.10, 0.17)]), color="plastid", width=2.2)
    # one wing, below and in front
    c.polygon(q(loop([(0.06, 0.02), (0.42, -0.10), (0.92, -0.10), (1.46, 0.00), (1.86, -0.22), (1.98, -0.56), (1.66, -0.82), (1.12, -0.74), (0.62, -0.42), (0.28, -0.12)])), fill="white", color="ink", width=1.1)
    for pts in ([(0.30, -0.10), (0.90, -0.30), (1.72, -0.34)], [(0.34, -0.14), (0.86, -0.46), (1.52, -0.66)]):
        c.spline(q(pts), color=tint("series2", 0.45), width=0.7)
    # the cup of sepals and the stalk
    line(c, *q([(-0.62, -0.38), (-0.36, -0.18), (-0.10, -0.02)]), color="ink", width=4.4)
    line(c, *q([(-0.62, -0.38), (-0.36, -0.18), (-0.10, -0.02)]), color="plastid", width=3.0)
    c.polygon(q([(-0.14, 0.08), (-0.06, 0.24), (0.02, 0.18), (0.10, 0.28), (0.14, 0.14), (0.24, 0.10), (0.17, 0.02), (0.22, -0.10), (0.06, -0.12), (-0.10, -0.10), (-0.18, -0.02)]), fill=LEAF, color="ink", width=1.0)


def rice(c, x, y):
    q = put(x, y)
    # the husks, 0.9 cm long
    for m, wide in ((-1, 1.0), (1, 0.75)):
        husk = np.array([(0.0, 0.0), (0.16 * wide, 0.12), (0.30 * wide, 0.40), (0.30 * wide, 0.70), (0.13 * wide, 0.90), (0.09 * wide, 0.62), (0.06 * wide, 0.30)])
        c.polygon(sh.place(loop(husk), (x + 0.02 * m, y), -48 * m, mirror=m < 0), fill=LEAF if m < 0 else YOUNG, color="ink", width=1.1)
    # six stamens; the threads bend over and the anthers hang
    for a, b, m in ((-0.60, 0.26, 1), (-0.38, 0.42, 1), (-0.14, 0.50, 1), (0.12, 0.50, 1), (0.36, 0.42, 1), (0.58, 0.26, 1)):
        d = 1 if a > 0 else -1
        top = (a - 0.05 * d, b + 0.30)
        line(c, *q([(0.02 * d, 0.06), (a * 0.45, b + 0.12), top, (a, b + 0.24)]), color="ink", width=0.8)
        c.polygon(sh.place(sh.capsule(0.23, 0.075), (x + a + 0.01 * d, y + b + 0.12), 90 + 6 * d), fill=tint("series2", 0.45), color="ink", width=0.7)
        c.path(q([(a + 0.01 * d, b + 0.21), (a + 0.01 * d, b + 0.03)]), color="ink", width=0.4)
    # two feathers on the ovary
    for m in (1, -1):
        p = curve([(0.02 * m, 0.10), (0.10 * m, 0.17), (0.24 * m, 0.17)], 30)
        for k in range(8, 30, 3):
            for s in (1, -1):
                c.path(q([p[k], p[k] + (0.03 * m, 0.055 * s)]), color="series4", width=0.8)
        c.path(q(p), color="series4", width=1.1)
    c.polygon(oval(x, y + 0.055, 0.045, 0.065), fill=YOUNG, color="ink", width=0.8)
    for m in (1, -1):
        c.polygon(q(loop([(0, -0.10), (0.05 * m, -0.05), (0.16 * m, 0.04), (0.06 * m, 0.0)])), fill=YOUNG, color="ink", width=0.7)
    line(c, *q([(0, -0.04), (0.01, -0.25), (0.05, -0.45)]), color="plastid", width=2.2)


@figure("p1-10-two-flowers", size=(W, H), aspect="equal",
        alt="Two flowers on one scale, with a bar of one centimetre. Left, a bean flower from the side with its petals spread: a tall round standard at the back, a long pale "
            "wing in front, and a keel rolled into a spiral with the tip of the style sticking out. Right, a rice flower less than one centimetre high: two green husks, spread "
            "like an open beak, six hanging anthers on thin threads and two small feathery stigmas.")
def two_flowers(c):
    c.view(0, W, 0, H)
    x, y = 0.72, 1.42
    bean(c, x, y)
    say(c, 1.62, 2.86, "standard", pos="right")
    lead(c, (1.60, 2.86), (1.34, 2.62))
    say(c, 2.32, 2.32, "keel", pos="right")
    lead(c, (2.30, 2.32), (2.00, 2.14))
    say(c, 2.48, 1.32, "wing", pos="right")
    lead(c, (2.46, 1.30), (2.26, 1.16))
    say(c, 0.10, 0.62, "sepals", pos="right")
    lead(c, (0.44, 0.74), (0.66, 1.34))
    rx, ry = 4.16, 1.30
    rice(c, rx, ry)
    say(c, 4.16, 2.62, "anther")
    lead(c, (4.16, 2.50), (4.27, 2.02))
    say(c, 5.24, 2.24, "husk", pos="left")
    lead(c, (5.00, 2.12), (4.88, 1.86))
    say(c, 4.60, 0.92, "stigma", pos="right")
    lead(c, (4.62, 1.00), (4.36, 1.43))
    c.path([(2.60, 0.22), (3.60, 0.22)], color="ink", width=2.0)
    say(c, 3.10, 0.38, "1 cm")
