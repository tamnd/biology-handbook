"""F9, Chapter 3, fig:f9-03-egg-tubes. The ovary of a queen bee as a scheme, from the numbers of Swammerdam. Not to scale."""

import math

from _f9_03 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint

EGGS = 17


def bundle(c, x, y, n, spread, high, red=None, width=1.6, duct=0.32):
    """n tubes that start apart at the top and run together at (x, y); below it a wide duct."""
    c.path([(x - duct / 2, y + 0.1), (x - duct / 2, y - 0.75)], color="ink", width=1.2)
    c.path([(x + duct / 2, y + 0.1), (x + duct / 2, y - 0.75)], color="ink", width=1.2)
    for k in sorted(range(n), key=lambda i: i == red):
        t = 2 * k / (n - 1) - 1
        top = (x + 0.35 * spread * t, y + high - 0.35 * t * t)
        pts = [(x + 0.4 * duct * t, y + 0.1), (x + 0.75 * spread * t, y + 0.33 * high), (x + 0.8 * spread * t, y + 0.62 * high), top]
        c.spline(pts, color="accent" if k == red else tint("ink", 0.35), width=width + 1.0 if k == red else width)
    return x


@figure("f9-03-egg-tubes", size=(w(1), 2.9), aspect="equal",
        alt="On the left a bundle of many thin tubes that run together into one duct, with one tube in red. In "
            "the middle the red tube drawn large, with 17 eggs that grow from top to bottom. On the right a small"
            " bundle of a few tubes, with the words worker, today: fewer than 10 tubes.")
def egg_tubes(c):
    c.view(0, 15.87, 0, 8.7)
    bundle(c, 3.0, 2.1, 27, 2.6, 5.9, red=18)
    words(c, 3.0, 0.7, ["queen: one ovary"], color="ink")
    # The tube drawn large: 17 eggs, the heights grow in equal steps.
    x = 8.3
    hs = [0.12 + 0.0345 * k for k in range(EGGS)]
    y, places = 8.15, []
    for h in hs:
        places.append((y - h / 2, h))
        y -= h + 0.012
    left, right = [(x - 0.1, 8.35)], [(x + 0.1, 8.35)]
    for yy, h in places:
        half = 0.13 + 0.3 * h
        left.append((x - half - 0.06, yy))
        right.append((x + half + 0.06, yy))
    left.append((x - 0.3, y - 0.12))
    right.append((x + 0.3, y - 0.12))
    c.spline(left, color="accent", width=1.6)
    c.spline(right, color="accent", width=1.6)
    for yy, h in places:
        half = 0.05 + 0.3 * h
        c.polygon([(x + half * math.cos(t), yy + h / 2 * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(40)]], fill=tint("ink", 0.82),
                  color="ink", width=0.8)
    assert len(places) == 17
    words(c, x, 0.7, ["one tube: 17 eggs"], color="ink")
    c.segment((5.45, 5.0), (7.35, 5.0), color="accent", width=1.0, arrow="->")
    bundle(c, 13.3, 3.6, 5, 0.75, 2.6, width=1.6, duct=0.24)
    words(c, 13.3, 0.95, ["worker, today:", "fewer than 10 tubes"], color="ink")
