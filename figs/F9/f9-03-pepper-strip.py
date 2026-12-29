"""F9, Chapter 3, fig:f9-03-pepper-strip. One cup of pepper water, 26 May to 9 June 1676. The dots are not a count."""

import math

from _f9_03 import CODE, cup, grain, scatter, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
X, Y, R = 2.4, 4.6, 1.95
GRAINS = [(X - 1.15, Y - 0.75, 20), (X + 0.95, Y + 1.05, 70), (X + 0.3, Y - 1.4, 140)]


def free(x, y, m=0.22):
    return math.hypot(x - X, y - Y) < R - m and all(math.hypot(x - a, y - b) > 0.3 + m for a, b, _ in GRAINS)


def spots(n, apart, seed, m=0.22):
    return scatter(n, lambda x, y: free(x, y, m), apart, seed, (X - R, X + R, Y - R, Y + R))


def show(p, dots=(), ovals=()):
    p.view(0, 4.8, 0, 6.8)
    cup(p, X, 0.35, 1.35, corns=False)
    for k, (dx, dy) in enumerate(((-0.45, 0.32), (-0.15, 0.24), (0.15, 0.24), (0.45, 0.32), (-0.28, 0.52), (0.03, 0.48), (0.32, 0.53))):
        grain(p, X + dx, 0.35 + dy, 0.13, 50 * k)
    p.segment((X, 1.55), (X, 2.55), color="muted", width=0.9)
    p.circle((X, Y), R, color="ink", width=1.3, fill="white")
    for x, y, t in GRAINS:
        grain(p, x, y, 0.27, t)
    for x, y in dots:
        p.circle((x, y), 0.065, color="ink", width=0.3, fill="ink")
    for k, (x, y) in enumerate(ovals):
        a = math.radians(k * 137.5)
        pts = [(x + 0.24 * math.cos(t) * math.cos(a) - 0.14 * math.sin(t) * math.sin(a),
                y + 0.24 * math.cos(t) * math.sin(a) + 0.14 * math.sin(t) * math.cos(a)) for t in [2 * math.pi * i / 24 for i in range(24)]]
        p.polygon(pts, fill="accent", color="accent", width=0.4)


@figure("f9-03-pepper-strip", size=(w(1), 2.15), panels=4, cols=4, aspect="equal",
        alt="Four cups with pounded pepper, each with a round field above it. 26 May: only grains of pepper. 2 "
            "June: three small dots. 4 June: the field is full of small dots. 9 June: fewer small dots and many "
            "larger red ovals.")
def strip(a, b, c, d):
    show(a)
    show(b, dots=[(X - 0.5, Y + 0.7), (X + 0.75, Y - 0.25), (X - 0.2, Y - 0.6)])
    show(c, dots=spots(75, 0.27, 3))
    both = spots(21, 0.48, 11, 0.36)
    show(d, dots=both[:9], ovals=both[9:])
    a.caption, b.caption, c.caption, d.caption = "26 May", "2 June", "4 June", "9 June"
