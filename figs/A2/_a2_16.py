"""Shapes for the figures of A2, Chapter 16: words, lines, plots, limbs and small things of the three rooms."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)
AIR = tint("water", 0.80)


def w(frac):
    """A part of the width of the text, in inches."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def line(c, *pts, color="ink", width=1.3, **kw):
    """A smooth line through the points."""
    c.spline([tuple(p) for p in pts], color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=None, angle=0.0, n=48):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    p = np.c_[a * np.cos(t), (b or a) * np.sin(t)]
    s, k = np.sin(np.radians(angle)), np.cos(np.radians(angle))
    return p @ np.array([[k, s], [-s, k]]) + np.array([x, y])


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def limb(c, pts, a, b, fill, color="ink", width=0.8, n=10):
    """An arm, a leg or a trunk: a tube through the points, a wide at the start and b at the end."""
    mid = np.asarray(sh.spline(list(pts), n), float)
    c.polygon(sh.tube(mid, np.linspace(a, b, len(mid))), fill=fill, color=color, width=width)


def oxygen(c, x, y, r=0.05, fill="accent"):
    """One molecule of oxygen, a pair of dots."""
    for d in (-0.75 * r, 0.75 * r):
        c.circle((x + d, y), r, fill=fill, color="ink", width=0.5)


class Plot:
    """Two axes with ticks and numbers. at(x, y) gives the place of a value on the canvas."""

    def __init__(self, c, box, xs, ys):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys

    def at(self, x, y):
        x0, y0, x1, y1 = self.box
        return (x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0))

    def frame(self, xt=(), yt=(), xname="", yname="", fmt="{:g}", xdown=0.33):
        c = self.c
        x0, y0, x1, y1 = self.box
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.8)
        for x in xt:
            p = self.at(x, self.ys[0])
            c.segment(p, (p[0], p[1] - 0.04), width=0.8)
            say(c, p[0], p[1] - 0.14, fmt.format(x))
        for y in yt:
            p = self.at(self.xs[0], y)
            c.segment(p, (p[0] - 0.04, p[1]), width=0.8)
            say(c, p[0] - 0.05, p[1], fmt.format(y), pos="left")
        if xname:
            say(c, (x0 + x1) / 2, y0 - xdown, xname)
        if yname:
            say(c, x0 - 0.05, y1 + 0.17, yname, pos="right")
