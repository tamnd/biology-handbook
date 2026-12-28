"""A1, Chapter 6, fig:a1-06-flat-guests (05-flat-guests-and-long-hunters.md). The liver fluke (28 mm long and 12 mm wide here, 0.082 inch
for a millimetre) and the front end and three pieces of the beef tapeworm (not to scale)."""

import numpy as np

from _a1_06 import bar, fluke, lead, say, w
from _layers import INNER
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.2
MM = 0.082
FLESH = tint("muted", 0.80)


def draw_fluke(c, x, y):
    q = fluke(c, x, y, 28 * MM, color=FLESH, edge="ink", width=0.9, angle=90)
    shapes = []
    for m in (1, -1):
        trunk = sh.spline([(0.40, 0), (0.355, m * 0.030), (0.24, m * 0.055), (0.0, m * 0.050), (-0.25, m * 0.036), (-0.42, m * 0.012)], 8)
        shapes.append(sh.tube(trunk, 0.020))
        for u in np.linspace(-0.36, 0.29, 14):
            y0 = np.interp(u, [-0.42, -0.25, 0.0, 0.24, 0.355], [0.012, 0.036, 0.050, 0.055, 0.030])
            r = np.interp(u, [-0.50, -0.36, -0.05, 0.22, 0.30, 0.345], [0, 0.10, 0.20, 0.215, 0.185, 0.15]) - 0.026
            v = (y0 + r) / 2
            shapes.append(sh.tube([(u, m * y0), (u - 0.010, m * v), (u - 0.022, m * r)], 0.012))
            if r - y0 > 0.07:
                shapes.append(sh.tube([(u - 0.010, m * v), (u + 0.008, m * (r - 0.012))], 0.009))
    for s in shapes:
        c.polygon(q(s), fill=INNER, color=None)
    for (u, r) in ((0.478, 0.055), (0.345, 0.078)):
        c.circle(q([(u, 0)])[0], r, fill="white", color="ink", width=1.0, n=40)
        c.circle(q([(u, 0)])[0], r * 0.42, fill="ink", color=None, n=30)
    return q


def piece(c, x, y, a, b, kind):
    """One piece of the band: young, grown with a branched tube, or full of eggs."""
    c.polygon(sh.blob(0.045, 0.045, 0, n=20) + (x, y - b), fill=FLESH, color="ink", width=0.9)
    c.rounded_rect(x - a, y - b, x + a, y + b, 0.06, fill=FLESH, color="ink", width=0.9)
    if kind == 0:
        return
    c.segment((x - a * 0.80, y), (x + a * 0.80, y), color="ink", width=1.0)
    if kind == 1:
        return
    us = np.linspace(-0.74, 0.74, 12)
    pts = []
    for u in us:
        for m in (1, -1):
            c.path([(x + a * u, y), (x + a * u + 0.02, y + m * b * 0.74)], color="ink", width=0.6)
            for v in (0.18, 0.36, 0.54, 0.72):
                pts += [(x + a * u + 0.035 * d + 0.01, y + m * b * v) for d in (1, -1)]
    c.stipple(pts, 0.032, color="ink", layer=2)


@figure("a1-06-flat-guests", size=(W, H), aspect="equal",
        alt="Two parts. Panel a: a liver fluke, broad like a leaf, with a cone in front, a sucker round the mouth, a second sucker behind it, and a gut with two branches "
            "that each have many side pockets. A bar gives ten millimetres. Panel b: a tapeworm, with a small knob with suckers at the left, a thin neck, and a band of "
            "flat pieces that get larger along the band. Three pieces are drawn in large, and the last is filled with dots for eggs. A label says that there is no gut.")
def guests(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)~liver fluke", pos="right")
    x, y = 0.62, 1.62
    q = draw_fluke(c, x, y)
    for (u, v), ly, words in (((0.478, -0.02), 2.72, "mouth sucker"), ((0.345, -0.03), 2.46, "second sucker"), ((-0.10, -0.12), 1.05, "gut")):
        p = q([(u, v)])[0]
        lx = 1.22 if words != "gut" else 1.36
        lead(c, p, (lx - 0.03, ly))
        say(c, lx, ly, words, pos="right")
    bar(c, x - 5 * MM, x + 5 * MM, 0.30, "10 mm")
    # the tapeworm
    x0 = 2.42
    say(c, x0, H - 0.12, "(b)~beef tapeworm", pos="right")
    y = 2.26
    n = 13
    xs = [x0 + 0.62]
    for k in range(n):
        xs.append(xs[-1] + 0.055 + 0.0165 * k)
    c.polygon(sh.tube([(x0 + 0.22, y), (x0 + 0.45, y), (x0 + 0.66, y)], [0.07, 0.06, 0.075]), fill=FLESH, color="ink", width=0.9)
    c.polygon(sh.blob(0.17, 0.155, 0, n=50, power=2.6) + (x0 + 0.17, y), fill=FLESH, color="ink", width=0.9)
    for m in (1, -1):
        c.polygon(sh.blob(0.052, 0.052, 0, n=30) + (x0 + 0.15, y + m * 0.078), fill="white", color="ink", width=0.9)
    for k in range(n):
        a, b = xs[k], xs[k + 1]
        r = 0.045 + 0.0125 * k
        c.polygon([(a, y - r * 0.90), (b, y - r), (b, y + r), (a, y + r * 0.90)], fill=FLESH, color="ink", width=0.7)
    lead(c, (x0 + 0.15, y + 0.13), (x0 + 0.26, 2.62))
    say(c, x0 + 0.26, 2.71, "suckers")
    lead(c, (x0 + 0.47, y + 0.03), (x0 + 0.98, 2.62))
    say(c, x0 + 1.00, 2.71, "neck")
    lead(c, (x0 + 1.52, y + 0.13), (x0 + 1.84, 2.62))
    say(c, x0 + 1.98, 2.71, "band, no gut")
    yb = 1.14
    for px, a, b, kind, words in ((x0 + 0.34, 0.17, 0.27, 0, "young"), (x0 + 1.06, 0.31, 0.31, 1, "grown"), (x0 + 2.12, 0.60, 0.31, 2, "full of eggs")):
        piece(c, px, yb, a, b, kind)
        say(c, px, yb - 0.50, words)
    say(c, x0 + 1.40, 0.30, "three pieces of the band in large")
