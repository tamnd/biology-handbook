"""Helpers shared by the figures of A2, Chapter 12, "Breathing". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

AIR = tint("water", 0.86)           # air in a room of the body
LUNG = tint("water", 0.72)
WATER = tint("water", 0.55)
RED = tint("energy", 0.34)          # blood with much oxygen
DARK = tint("energy", 0.06)         # blood low in oxygen: a dark red
PLASMA = tint("rna", 0.78)
WALL = tint("membrane", 0.72)
MUSCLE = tint("energy", 0.74)
PALE = tint("ink", 0.88)
FAINT = tint("ink", 0.94)
GREY = tint("ink", 0.62)
SOFT = tint("accent", 0.80)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def inch(c, W, H):
    """One unit of the canvas is one inch, and the view is W by H."""
    c.view(0, W, 0, H)
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def rect(c, x0, y0, x1, y1, **kw):
    kw.setdefault("color", "ink")
    kw.setdefault("width", 0.9)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def oval(x, y, a, b=0.0, angle=0.0, n=48):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def closed(*pts, n=10):
    """A smooth closed outline through the points."""
    return sh.spline(list(pts), n, closed=True)


def number(c, x, y, n, r=0.095):
    c.circle((x, y), r, fill="accent", color=None)
    say(c, x, y, str(n), color="white")


def profile(r, n=30):
    """The outline of a red cell cut through its middle, long axis upright, half length r."""
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    u = np.sin(t)
    v = np.cos(t) * (0.5 + 2.6 * u**2 - 1.45 * u**4)
    v = v / v.max() * 0.30 * r
    return np.vstack([np.stack([-v, u * r], 1), np.stack([v, u * r], 1)[::-1][1:-1]])


def red_cell(c, x, y, r, angle=0.0, fill=RED, width=0.8):
    c.polygon(sh.place(profile(r), (x, y), angle), fill=fill, color="energy", width=width)


def disc(c, x, y, r, fill=RED, dent=tint("energy", 0.66), tilt=0.86):
    """A red cell from its face, a little tilted."""
    c.polygon(oval(x, y, r, r * tilt), fill=fill, color="energy", width=0.8)
    c.polygon(oval(x, y, r * 0.42, r * 0.42 * tilt), fill=dent, color=None)


def chest(c, x, y, s=1.0, low=0.0, full=0.0, ribs=True):
    """A chest from the front. (x, y) is the middle of its lower edge, s = 1 is 0.62 inch wide.
    low = 0 to 1 moves the dome of the diaphragm down, full = 0 to 1 makes the cage wider."""
    def q(pts):
        return np.array([(x + s * a * (1 + 0.10 * full), y + s * b) for a, b in pts])

    dome = 0.34 - 0.17 * low
    foot = 0.10
    side = [(0.31, foot), (0.31, 0.26), (0.27, 0.50), (0.17, 0.68), (0.065, 0.74)]
    left = [(-a, b) for a, b in side]
    floor = sh.spline([(-0.31, foot), (-0.20, dome * 0.93), (-0.02, dome), (0.18, dome * 0.93), (0.31, foot)], 10)
    cage = np.vstack([sh.spline(side, 8), sh.spline(left[::-1], 8)])
    c.polygon(q(np.vstack([cage, floor])), fill=FAINT, color=None)
    for m in (-1, 1):
        lung = closed((m * 0.05, dome + 0.04), (m * 0.14, dome * 0.98 + 0.02), (m * 0.255, foot + 0.045 + 0.62 * (dome - foot)), (m * 0.265, 0.34), (m * 0.225, 0.50), (m * 0.13, 0.64), (m * 0.055, 0.60), (m * 0.045, 0.45), n=6)
        c.polygon(q(lung), fill=LUNG, color="ink", width=0.7)
        c.path(q([(0, 0.62), (m * 0.09, 0.50)]), width=1.8)
    c.path(q([(0, 0.92), (0, 0.61)]), width=3.6)
    c.path(q([(0, 0.93), (0, 0.61)]), color="white", width=2.0)
    for part in (side, left):
        c.path(q(sh.spline(part, 8)), width=1.3)
    c.path(q(floor), color="accent", width=2.0)
    return q


class Plot:
    """Axes in a box (x0, y0, x1, y1) of the page, in inches. tip=False gives an axis of names, with no arrow."""

    def __init__(self, c, box, xr, yr):
        self.c, self.box, self.xr, self.yr = c, box, xr, yr

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        return x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (x1 - x0), y0 + (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (y1 - y0)

    def axes(self, xticks, yticks, xlabel="", ylabel="", xnames=None, ynames=None, drop=0.40, over=0.10, tip=True):
        c, (x0, y0, x1, y1) = self.c, self.box
        if tip:
            c.arrow((x0, y0), (x1 + over, y0), width=0.8)
        else:
            c.segment((x0, y0), (x1 + over, y0), width=0.8)
        c.arrow((x0, y0), (x0, y1 + over), width=0.8)
        for k, t in enumerate(xticks):
            x = self(t, self.yr[0])[0]
            c.segment((x, y0), (x, y0 - 0.04), width=0.7)
            c.label((x, y0 - 0.05), xnames[k] if xnames else f"{t:g}", pos="below", tick=True)
        for k, t in enumerate(yticks):
            y = self(self.xr[0], t)[1]
            c.segment((x0, y), (x0 - 0.04, y), width=0.7)
            c.label((x0 - 0.05, y), ynames[k] if ynames else f"{t:g}", pos="left", tick=True)
        if xlabel:
            say(c, (x0 + x1) / 2, y0 - drop, xlabel)
        if ylabel:
            say(c, x0 - 0.30, y1 + over + 0.14, ylabel, pos="right", gap=0)

    def curve(self, f, a, b, n=200, **kw):
        kw.setdefault("color", "accent")
        kw.setdefault("width", 1.8)
        self.c.path([self(x, f(x)) for x in np.linspace(a, b, n)], **kw)

    def dot(self, x, y, r=2.6, color="ink", **kw):
        self.c.point(self(x, y), color=color, r=r, **kw)

    def guide(self, *pts, color="mutedtext", **kw):
        self.c.path([self(*p) for p in pts], color=color, width=0.7, dash="dashed", **kw)


def blood(p):
    """The saturation of human blood at pH 7.40 and 37 degrees, after Severinghaus (1979)."""
    return 1 / (23400 / (p**3 + 150 * p) + 1) if p > 0 else 0.0


def hill(p, half=26.8, n=2.7):
    return p**n / (half**n + p**n) if p > 0 else 0.0


def breath(t):
    """The share of one breath that is in the chest, t from 0 to 1 of the time of a breath: in, out, a short rest."""
    t = t % 1.0
    if t < 0.38:
        return 0.5 * (1 - math.cos(math.pi * t / 0.38))
    if t < 0.88:
        u = (t - 0.38) / 0.50
        return 0.5 * (1 + math.cos(math.pi * u**0.8))
    return 0.0
