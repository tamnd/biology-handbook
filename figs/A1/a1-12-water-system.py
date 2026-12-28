"""A1, Chapter 12, fig:a1-12-water-system (section 2). The canals of a starfish from above, and a cut across one arm."""

import numpy as np

from _a1_12 import ARMS, CODE, SKIN, lead, oval, polar, say, star, w  # noqa: F401
from _layers import inner, legend, middle, outer
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
WATER = "water"


def canal(c, pts, wide=2.6, closed=False):
    """A tube of water with a dark edge."""
    c.path(pts, color="ink", width=wide + 1.4, closed=closed)
    c.path(pts, color=WATER, width=wide, closed=closed)


@figure("a1-12-water-system", size=(W, H), aspect="equal",
        alt="Left: the outline of a starfish with a sieve plate, a short canal, a ring round the mouth, and five canals into the arms with side branches that end in round feet."
            " Right: a cut across one arm in layer colours, with plates in the wall, two digestive glands, a radial canal over the nerve cord in the groove, and two tube feet with"
            " a bladder above each.")
def water(c):
    c.view(0, W, 0, H)
    x, y, r = 1.32, 1.72, 1.3
    c.spline(star() * r + np.array([x, y]), closed=True, fill=SKIN, color="ink", width=0.8)
    for a in ARMS:
        for d in np.linspace(0.32, 0.86, 6):
            p = polar(x, y, d * r, a)
            v = (0.125 if d < 0.8 else 0.08) * r
            for m in (-1, 1):
                q = polar(*p, v, a + 90 * m)
                c.segment(p, q, color="ink", width=1.0)
                c.circle(q, 0.042, fill=WATER, color="ink", width=0.7, n=20)
    for a in ARMS:
        canal(c, [polar(x, y, 0.19 * r, a), polar(x, y, 0.94 * r, a)])
    ring = np.array([polar(x, y, 0.19 * r, a) for a in np.linspace(0, 360, 48, endpoint=False)])
    s = polar(x, y, 0.40 * r, 54)
    canal(c, [polar(x, y, 0.19 * r, 54), s])
    canal(c, ring, closed=True)
    c.circle(s, 0.075, fill="white", color="ink", width=0.9, n=30)
    for a in range(0, 360, 60):
        c.circle(polar(*s, 0.04, a), 0.011, fill="ink", color=None, n=10)
    say(c, 2.02, 2.95, "sieve plate", pos="right")
    lead(c, (2.03, 2.87), polar(*s, 0.08, 60))
    say(c, 0.02, 2.95, "radial canal", pos="right")
    lead(c, (0.86, 2.87), (x - 0.02, y + 0.98))
    say(c, x, 0.72, "ring canal")
    lead(c, (x, 0.81), (x, y - 0.18 * r))
    # the cut
    X, Y = 4.12, 1.62
    half = [(0.0, 0.86), (0.36, 0.8), (0.68, 0.58), (0.86, 0.22), (0.9, -0.14), (0.76, -0.34), (0.56, -0.3), (0.32, -0.1), (0.0, 0.03)]
    out = np.vstack([np.array(half), np.array(half[1:-1][::-1]) * np.array([-1, 1])])
    out = sh.spline(out, n=8, closed=True) + np.array([X, Y])
    if sh.area(out) < 0:
        out = out[::-1]
    outer(c, out)
    flesh = sh.offset(out, -0.05)
    cave = [(0.0, 0.67), (0.32, 0.6), (0.56, 0.42), (0.7, 0.16), (0.72, -0.08), (0.58, -0.1), (0.34, 0.1), (0.0, 0.22)]
    cave = np.vstack([np.array(cave), np.array(cave[1:-1][::-1]) * np.array([-1, 1])])
    cave = sh.spline(cave, n=8, closed=True) + np.array([X, Y])
    middle(c, flesh, holes=[cave])
    c.polygon(cave, fill="white", color="ink", width=0.5)
    # plates in the wall
    for a in (20, 48, 76, 104, 132, 160):
        u = np.radians(a)
        p = np.array([X + 0.795 * np.cos(u), Y - 0.02 + 0.75 * np.sin(u)])
        c.polygon(sh.place(sh.blob(0.125, 0.04, 0, n=30, power=3), tuple(p), a + 90, 1), fill="white", color="ink", width=0.7)
    for m in (-1, 1):
        c.polygon(sh.place(sh.blob(0.1, 0.035, 0, n=30, power=3), (X + 0.14 * m, Y + 0.105), -12 * m, 1), fill="white", color="ink", width=0.7)
        # digestive gland
        g = oval(X + 0.24 * m, Y + 0.47, 0.17, 0.09, n=60)
        inner(c, g, oval(X + 0.24 * m, Y + 0.47, 0.08, 0.03, n=60))
        # foot, bladder and branch
        c.path([(X, Y - 0.09), (X + 0.33 * m, Y - 0.13)], color="ink", width=2.6)
        c.path([(X, Y - 0.09), (X + 0.33 * m, Y - 0.13)], color=WATER, width=1.4)
        p = sh.spline(np.array([(X + 0.40 * m, Y + 0.2), (X + 0.36 * m, Y - 0.1), (X + 0.40 * m, Y - 0.45), (X + 0.47 * m, Y - 0.8)]), n=8)
        c.polygon(sh.tube(p, np.full(len(p), 0.1)), fill=WATER, color="ink", width=0.7)
        c.polygon(oval(X + 0.47 * m, Y - 0.81, 0.11, 0.035), fill=WATER, color="ink", width=0.7)
        c.polygon(oval(X + 0.44 * m, Y + 0.2, 0.115, 0.12), fill=WATER, color="ink", width=0.7)
    c.circle((X, Y - 0.09), 0.065, fill=WATER, color="ink", width=0.8, n=30)
    c.polygon(oval(X, Y - 0.215, 0.09, 0.035), fill="ink", color=None)
    c.segment((3.3, Y - 0.85), (4.94, Y - 0.85), color="muted", width=1.6)
    # names
    say(c, X, 3.2, "digestive gland")
    lead(c, (X, 3.1), (X, Y + 0.72), (X - 0.12, Y + 0.51))
    say(c, 4.72, 2.86, "plate", pos="right")
    lead(c, (4.82, 2.77), (X + 0.58, Y + 0.57))
    say(c, 2.75, 2.42, "bladder", pos="right")
    lead(c, (3.0, 2.33), (X - 0.47, Y + 0.23))
    say(c, 2.5, 1.0, "tube foot", pos="right")
    lead(c, (3.1, 1.02), (X - 0.42, Y - 0.5))
    say(c, 4.72, 0.55, "radial canal")
    lead(c, (4.42, 0.64), (X + 0.055, Y - 0.12))
    say(c, 3.72, 0.55, "nerve cord")
    lead(c, (3.96, 0.64), (X - 0.045, Y - 0.23))
    legend(c, 0.9, 0.12, [("outer", "outer layer", 1.3), ("middle", "middle layer", 1.4), ("inner", "inner layer")])
