"""Helpers shared by the figures of F12, Chapter 13, "A cold, a fever". One unit of a drawing is one inch on the page.

A head from the side is one unit tall and looks to the left; `put` moves, turns, mirrors and scales it.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)

# How a grown-up feels on the days 1 to 14 of a usual cold: 0 is well, 1 is the bottom. A drawing of the course that Heikkinen and Jarvinen 2003 describe.
COURSE = [(1.0, 0.0), (1.5, 0.30), (2.0, 0.66), (2.5, 0.92), (3.0, 1.0), (3.5, 0.95), (4.0, 0.82), (5.0, 0.58), (6.0, 0.40), (7.0, 0.26), (8.0, 0.15), (9.0, 0.06), (10.0, 0.0)]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def limb(c, pts, wide, fill="white", width=0.9):
    """An arm or a leg: a tube round a smooth line."""
    c.polygon(sh.tube(sh.spline(list(pts), 10), wide), fill=fill, color="ink", width=width)


def face(c, q, eye="open", k=1.0, fill="white"):
    """A head from the side, one unit tall, looking to the left."""
    p = sh.spline([(-0.12, -0.60), (-0.13, -0.45), (-0.30, -0.41), (-0.375, -0.35), (-0.37, -0.255), (-0.355, -0.215), (-0.395, -0.17), (-0.385, -0.125), (-0.475, -0.09),
                   (-0.455, -0.045), (-0.40, 0.06), (-0.405, 0.14), (-0.375, 0.29), (-0.26, 0.44), (-0.04, 0.52), (0.21, 0.48), (0.39, 0.31), (0.445, 0.09), (0.40, -0.12),
                   (0.30, -0.27), (0.265, -0.42), (0.29, -0.60)], 8)
    c.polygon(q(p), fill=fill, color=None)
    c.path(q(p), color="ink", width=1.1 * k)
    line(c, *q([(-0.355, -0.215), (-0.30, -0.225), (-0.26, -0.215)]), width=0.9 * k)
    if eye == "shut":
        line(c, *q([(-0.355, 0.045), (-0.31, 0.02), (-0.255, 0.035)]), width=1.2 * k)
    elif eye == "open":
        c.polygon(q(closed((-0.365, 0.045), (-0.32, 0.085), (-0.255, 0.05), (-0.32, 0.015), n=6)), fill="white", color="ink", width=0.8 * k)
        c.polygon(q(oval(-0.335, 0.048, 0.022, 0.030, n=16)), fill="ink", color=None)


def ear(c, q, k=1.0):
    line(c, *q([(0.05, 0.06), (0.10, 0.10), (0.15, 0.04), (0.10, -0.06), (0.06, -0.09)]), width=0.9 * k)


def cup(c, x, y, s=1.0, steam=False):
    """A cup with its middle bottom at (x, y)."""
    q = put(x, y, s)
    line(c, *q([(0.10, 0.13), (0.17, 0.12), (0.16, 0.05), (0.08, 0.04)]), width=1.2)
    c.polygon(q([(-0.11, 0.16), (-0.085, 0.0), (0.085, 0.0), (0.11, 0.16)]), fill="white", color="ink", width=1.0)
    c.polygon(q(oval(0, 0.16, 0.11, 0.022, n=24)), fill=DARK, color="ink", width=0.8)
    if steam:
        for u in (-0.04, 0.04):
            line(c, *q([(u, 0.21), (u + 0.025, 0.26), (u - 0.01, 0.31), (u + 0.02, 0.36)]), width=0.8, color="muted")


def hair(c, q, fill, long=False, k=1.0):
    """Short hair, or hair that falls to the neck."""
    low = [(0.47, -0.20), (0.44, -0.52), (0.24, -0.54), (0.20, -0.20)] if long else [(0.40, -0.16), (0.28, -0.24), (0.20, -0.06)]
    c.polygon(q(closed((-0.39, 0.24), (-0.28, 0.45), (-0.04, 0.545), (0.22, 0.50), (0.41, 0.32), (0.465, 0.08), *low, (0.10, 0.12), (-0.06, 0.24), (-0.26, 0.25), n=6)), fill=fill,
              color="ink", width=0.8 * k)


def tissue_box(c, x, y, s=1.0):
    """A box with a tissue that sticks out; its middle bottom is at (x, y)."""
    q = put(x, y, s)
    c.polygon(q([(-0.17, 0.0), (0.17, 0.0), (0.17, 0.15), (-0.17, 0.15)]), fill=RED, color="ink", width=0.9)
    c.polygon(q([(-0.07, 0.15), (-0.10, 0.27), (-0.03, 0.24), (0.02, 0.32), (0.06, 0.24), (0.11, 0.26), (0.07, 0.15)]), fill="white", color="ink", width=0.8)


def crumpled(c, x, y, s=1.0):
    """A used tissue."""
    q = put(x, y, s)
    c.polygon(q([(-0.09, 0.0), (-0.11, 0.06), (-0.05, 0.07), (-0.03, 0.12), (0.03, 0.09), (0.09, 0.10), (0.08, 0.04), (0.11, 0.0)]), fill="white", color="ink", width=0.8)
    c.path(q([(-0.04, 0.02), (0.0, 0.06), (0.05, 0.03)]), color="ink", width=0.5)


def thermometer(c, x, y0, y1, now, target, lo=36.0, hi=40.0, wide=0.10, ticks=(), k=1.0):
    """An upright thermometer between y0 and y1 with its column at `now` and the mark of the target. Gives the height of a temperature."""
    def at(t):
        return y0 + (y1 - y0) * (t - lo) / (hi - lo)
    r = wide * 0.95
    top = y1 + wide * 0.7
    a = np.radians(np.linspace(0, 180, 20))
    tube = [(x + wide / 2, y0 - r)] + [(x + wide / 2 * np.cos(u), top + wide / 2 * np.sin(u)) for u in a] + [(x - wide / 2, y0 - r)]
    c.polygon(tube, fill="white", color="ink", width=1.0 * k)
    c.circle((x, y0 - r * 1.5), r, fill=GREY, color="ink", width=1.0 * k)
    d = wide * 0.24
    c.polygon([(x - d, y0 - r * 1.5), (x + d, y0 - r * 1.5), (x + d, at(now)), (x - d, at(now))], fill=GREY, color=None)
    for t in ticks:
        c.segment((x - wide / 2 - 0.05, at(t)), (x - wide / 2, at(t)), color="ink", width=0.8)
        say(c, x - wide / 2 - 0.05, at(t), str(int(t)), pos="left")
    m = at(target)
    u = x + wide / 2 + 0.01
    c.polygon([(u, m), (u + 0.13, m + 0.065), (u + 0.13, m - 0.065)], fill="accent", color="accent", width=0.6)
    c.segment((x - wide / 2, m), (x + wide / 2, m), color="accent", width=1.8 * k)
    return at


def germ(c, x, y, s=1.0, k=1.0):
    """A virus, much enlarged: a coat of many pieces round a coiled strand. Its radius is s."""
    n = 18
    c.circle((x, y), 0.80 * s, fill="white", color=None)
    for i in range(n):
        a = 2 * np.pi * i / n
        c.circle((x + 0.88 * s * np.cos(a), y + 0.88 * s * np.sin(a)), 0.145 * s, fill=RED, color="ink", width=0.7 * k)
    t = np.linspace(0, 1, 240)
    r = 0.60 * s * np.sqrt(0.03 + 0.97 * t) * (1 + 0.13 * np.sin(2 * np.pi * 11 * t))
    b = 2 * np.pi * 3.4 * t
    c.path(np.stack([x + r * np.cos(b), y + r * np.sin(b)], axis=1), color="ink", width=1.0 * k)
