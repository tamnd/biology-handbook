"""Helpers shared by the figures of M1, Chapter 10, "How enzymes speed up reactions". One unit of a drawing is one inch on
the page. An enzyme is plum, its substrate is blue (series1), a phosphate is a small white or brown circle."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "M1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
PLUM = tint("protein", 0.72)
SUB = tint("series1", 0.55)
PHOS = tint("series2", 0.45)
WET = tint("water", 0.80)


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


def route(c, stops, color="ink", width=1.6, dash="solid"):
    """A smooth energy path through its levels, tops and dips; it is flat at each of them."""
    pts = []
    for (x0, y0), (x1, y1) in zip(stops, stops[1:], strict=False):
        for t in np.linspace(0, 1, 40):
            pts.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * 0.5 * (1 - math.cos(math.pi * t))))
    c.path(pts, color=color, width=width, dash=dash)


class Plot:
    """A graph inside a drawing in inches: P(x, y) gives the place of a data point."""

    def __init__(self, c, box, xr, yr):
        self.c, self.box, self.xr, self.yr = c, box, xr, yr

    def __call__(self, x, y):
        (a, b, d, e), (x0, x1), (y0, y1) = self.box, self.xr, self.yr
        return (a + (d - a) * (x - x0) / (x1 - x0), b + (e - b) * (y - y0) / (y1 - y0))

    def frame(self, xticks, yticks, over=0.12):
        c, (a, b, d, e) = self.c, self.box
        c.arrow((a, b), (d + over, b), width=0.8)
        c.arrow((a, b), (a, e + over), width=0.8)
        for x, words in xticks:
            p = self(x, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.05), width=0.8)
            say(c, p[0], p[1] - 0.17, words)
        for y, words in yticks:
            p = self(self.xr[0], y)
            c.segment(p, (p[0] - 0.05, p[1]), width=0.8)
            say(c, p[0] - 0.05, p[1], words, pos="left", gap=1.5)


def ring(c, x, y, r=0.15, fill=SUB, color="series1", width=1.1):
    """Glucose as a six-sided ring."""
    c.polygon([(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)], fill=fill, color=color, width=width)


def turn(p, about, deg):
    a = math.radians(deg)
    q = np.asarray(p, float) - about
    return q @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + about


LOWER = np.array([(-0.30, -0.10), (-0.20, -0.18), (0.0, -0.205), (0.22, -0.19), (0.42, -0.17), (0.56, -0.22), (0.62, -0.38), (0.50, -0.58), (0.18, -0.70), (-0.22, -0.68), (-0.55, -0.48), (-0.68, -0.16)])


def lobes(c, x, y, s=1.0, opened=0.0, fill=PLUM, color="protein", width=1.3):
    """An enzyme of two lobes with a cleft that opens to the right; the upper lobe is turned up by `opened` degrees."""
    up = turn(LOWER * [1, -1] * [0.94, 0.92], np.array([-0.42, 0.0]), opened)[::-1]
    pts = np.vstack([LOWER, up])
    c.spline([(x + s * a, y + s * b) for a, b in pts], closed=True, fill=fill, color=color, width=width)


def atp(c, x, y, n=3, s=1.0):
    """ATP (n = 3) or ADP (n = 2) as a square body with its chain of round phosphates to the left."""
    r = 0.052 * s
    c.rounded_rect(x - 0.09 * s, y - 0.09 * s, x + 0.09 * s, y + 0.09 * s, 0.03, fill=PALE, color="ink", width=0.9)
    for k in range(n):
        c.circle((x - 0.09 * s - r - 2 * r * k, y), r, fill=PHOS, color="ink", width=0.8)


def crystal(c, x, y, r, tip=0.0, fill=FAINT, width=0.9):
    """An eight-sided crystal, like two pyramids joined at their bases, seen a little from above."""
    a = {"t": (0, 1.12), "b": (0, -1.12), "l": (-0.92, 0.08), "r": (0.92, -0.08), "f": (0.24, -0.26)}
    p = {k: turn(np.array(v) * r, np.array([0.0, 0.0]), tip) + np.array([x, y]) for k, v in a.items()}
    c.polygon([p["t"], p["r"], p["b"], p["l"]], fill=fill, color="ink", width=width)
    c.polygon([p["t"], p["r"], p["f"]], fill=tint("muted", 0.72), color="ink", width=width * 0.7)
    c.polygon([p["l"], p["f"], p["b"]], fill=tint("muted", 0.60), color="ink", width=width * 0.7)
    c.path([p["l"], p["f"], p["r"]], color="ink", width=width * 0.7)
