"""Helpers shared by the figures of B1, Chapter 7, "Counting microbes". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "B1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
WATER = tint("accent", 0.88)
JELLY = tint("muted", 0.90)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def rod(x, y, length, thick, angle=0.0, n=14):
    """The outline of a rod with round ends, `length` long in all."""
    r = thick / 2
    h = max(length / 2 - r, 0)
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    right = np.stack([h + r * np.cos(t), r * np.sin(t)], axis=1)
    p = np.vstack([right, -right])
    a = math.radians(angle)
    return p @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + [x, y]


def cell(c, x, y, length=0.20, thick=0.08, angle=0.0, fill=GREY, color="ink", width=0.7):
    c.polygon(rod(x, y, length, thick, angle), fill=fill, color=color, width=width)


def chain(c, x, y, n, length=0.14, thick=0.075, angle=0.0, fill=GREY, color="ink", width=0.7):
    a = math.radians(angle)
    for k in range(n):
        d = (k - (n - 1) / 2) * length
        cell(c, x + d * math.cos(a), y + d * math.sin(a), length, thick, angle, fill, color, width)


def dish(c, x, y, r, fill=JELLY):
    """A plate from above: the rim and the jelly."""
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    c.circle((x, y), r * 0.93, fill=fill, color="muted", width=0.5)


def tube(c, x, y, wide, high, fill=WATER, level=0.72):
    """A test tube with its mouth at the top and its round bottom at y - high / 2."""
    r = wide / 2
    t = np.linspace(math.pi, 2 * math.pi, 20)
    bowl = [(x + r * math.cos(a), y - high / 2 + r + r * math.sin(a)) for a in t]
    top = y - high / 2 + level * high
    c.polygon([(x - r, top), *bowl, (x + r, top)], fill=fill, color=None)
    c.path([(x - r, y + high / 2), *bowl, (x + r, y + high / 2)], color="ink", width=1.0)
    c.path([(x - r, top), (x + r, top)], color="muted", width=0.7)
    c.path([(x - r - 0.03, y + high / 2), (x + r + 0.03, y + high / 2)], color="ink", width=1.4)


def scatter(rng, n, r, gap):
    """n places in a circle of radius r, no two nearer than gap, from the random stream rng."""
    out = []
    while len(out) < n:
        a, d = 2 * math.pi * rng.random(), r * math.sqrt(rng.random())
        p = (d * math.cos(a), d * math.sin(a))
        if all(math.dist(p, q) >= gap for q in out):
            out.append(p)
    return out


class Scale:
    """An axis on the page: the value v0 lies at p0 and v1 at p1, in inches. Every mark and every tick goes through it."""

    def __init__(self, v0, v1, p0, p1, log=False):
        self.f = math.log10 if log else float
        self.a, self.b, self.p0, self.p1 = self.f(v0), self.f(v1), p0, p1

    def __call__(self, v):
        return self.p0 + (self.f(v) - self.a) / (self.b - self.a) * (self.p1 - self.p0)


def frame(c, sx, sy, xticks, yticks):
    """The two axes of a plot, with (value, label) for each tick."""
    c.path([(sx.p0, sy.p1), (sx.p0, sy.p0), (sx.p1, sy.p0)], color="ink", width=0.9)
    for v, lab in xticks:
        x = sx(v)
        c.segment((x, sy.p0), (x, sy.p0 - 0.045), color="ink", width=0.9)
        if lab:
            say(c, x, sy.p0 - 0.14, lab)
    for v, lab in yticks:
        y = sy(v)
        c.segment((sx.p0, y), (sx.p0 - 0.045, y), color="ink", width=0.9)
        if lab:
            say(c, sx.p0 - 0.05, y, lab, pos="left")
