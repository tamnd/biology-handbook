"""Helpers shared by the figures of A2, Chapter 8, "Hormones in outline". One unit of a drawing is one inch on the page.

Insulin is a round dot in the accent colour, glucagon a dark triangle and glucose a white hexagon in every figure of the chapter."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
LINE = 0.165
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
ROSE = tint("accent", 0.62)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """Words in lines, the first one at (x, y)."""
    for k, one in enumerate(words):
        say(c, x, y - LINE * k, one, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def closed(pts, n=10):
    return sh.spline(pts, n, closed=True)


def placed(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


# --- molecules --------------------------------------------------------------------------------------------------------
def glucose(c, x, y, r=0.05):
    a = np.radians(30 + 60 * np.arange(6))
    c.polygon(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), fill="white", color="ink", width=0.9)


def insulin(c, x, y, r=0.04):
    c.circle((x, y), r, fill="accent", color=None, n=20)


def glucagon(c, x, y, r=0.056):
    a = np.radians(90 + 120 * np.arange(3))
    c.polygon(np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1), fill="ink", color=None)


# --- organs -----------------------------------------------------------------------------------------------------------
LIVER = [(-0.50, 0.14), (-0.40, 0.30), (-0.15, 0.33), (0.15, 0.27), (0.42, 0.20), (0.52, 0.12), (0.34, 0.02), (0.08, -0.08), (-0.14, -0.20), (-0.36, -0.28), (-0.48, -0.14)]
PANCREAS = [(-0.50, -0.02), (-0.46, 0.12), (-0.30, 0.17), (-0.12, 0.10), (0.12, 0.13), (0.36, 0.17), (0.50, 0.16), (0.50, 0.08), (0.34, 0.04), (0.10, -0.01), (-0.14, -0.05), (-0.26, -0.18), (-0.42, -0.18)]
KIDNEY = [(0.02, 0.50), (-0.20, 0.42), (-0.30, 0.14), (-0.28, -0.18), (-0.14, -0.44), (0.08, -0.48), (0.20, -0.32), (0.16, -0.12), (0.08, 0.0), (0.14, 0.16), (0.22, 0.32), (0.16, 0.46)]
WING = [(0.05, -0.12), (0.06, 0.02), (0.14, 0.20), (0.22, 0.36), (0.30, 0.34), (0.36, 0.12), (0.34, -0.12), (0.24, -0.26), (0.12, -0.22)]


def organ(c, shape, x, y, s, fill=SHADE, width=0.9, angle=0.0, mirror=False):
    p = placed(closed(shape), x, y, s, angle, mirror)
    c.polygon(p, fill=fill, color="ink", width=width)
    return p


def muscle(c, x, y, s, fill=ROSE):
    """A spindle with a tendon at each end."""
    t = np.linspace(-1, 1, 40)
    h = 0.17 * (1 - t**2) ** 0.8
    c.path([(x - 0.62 * s, y), (x + 0.62 * s, y)], color="ink", width=2.6)
    c.polygon(np.vstack([np.stack([x + 0.46 * s * t, y + s * h], axis=1), np.stack([x + 0.46 * s * t[::-1], y - s * h[::-1]], axis=1)]), fill=fill, color="ink", width=0.9)
    for k in (-0.5, 0.0, 0.5):
        c.path(np.stack([x + 0.40 * s * t, y + s * k * h], axis=1), color="ink", width=0.45)


def thyroid(c, x, y, s, fill=ROSE, pipe=True):
    """The gland from the front on the windpipe."""
    if pipe:
        c.polygon([(x - 0.13 * s, y - 0.46 * s), (x + 0.13 * s, y - 0.46 * s), (x + 0.13 * s, y + 0.44 * s), (x - 0.13 * s, y + 0.44 * s)], fill="white", color="ink", width=0.8)
        for u in np.arange(-0.38, 0.42, 0.12):
            c.segment((x - 0.13 * s, y + u * s), (x + 0.13 * s, y + u * s), color="ink", width=0.5)
    both = sh.union([placed(closed(WING), x, y, s), placed(closed(WING), x, y, s, mirror=True), oval(x, y - 0.09 * s, 0.12 * s, 0.07 * s)], 0.012 * s)
    for p in ([both] if isinstance(both, np.ndarray) else both):
        c.polygon(np.asarray(p), fill=fill, color="ink", width=0.9)


def cell(c, x, y, r, fill="white", rough=0.05, seed=1, core=True):
    c.polygon(sh.blob(r, r, rough, rs=sh.rng("a2-08", seed), n=48) + np.array([x, y]), fill=fill, color="ink", width=0.9)
    if core:
        c.circle((x, y), 0.34 * r, fill=GREY, color=None, n=24)


def cup(c, x, y, angle, s=0.07, width=1.6, color="ink"):
    """A receptor: an open cup with a short stem. The mouth looks along the angle."""
    a = np.radians(np.linspace(-90, 90, 13))
    p = np.stack([-np.cos(a) * s * 0.9 + s * 0.35, np.sin(a) * s * 0.85], axis=1)
    q = lambda v: placed(v, x, y, 1.0, angle)
    c.path(q(p), color=color, width=width)
    c.path(q([(-0.55 * s, 0), (-1.35 * s, 0)]), color=color, width=width)


def vessel(c, pts, wide, fill=SHADE):
    """A blood vessel along the line pts, open at both ends."""
    p = sh.spline(pts, 16) if len(pts) > 2 else np.asarray(pts, float)
    nr = sh.normals(p) * wide / 2
    c.polygon(np.vstack([p + nr, (p - nr)[::-1]]), fill=fill, color=None)
    c.path(p + nr, color="ink", width=1.0)
    c.path(p - nr, color="ink", width=1.0)


# --- plots ------------------------------------------------------------------------------------------------------------
class Plot:
    """A plot in the box (x0, y0, x1, y1) of a drawing whose unit is the inch."""

    def __init__(self, c, xr, yr, place):
        self.c, self.xr, self.yr, self.box = c, xr, yr, place

    def __call__(self, x, y):
        (a, b), (p, q), (x0, y0, x1, y1) = self.xr, self.yr, self.box
        return (x0 + (x - a) * (x1 - x0) / (b - a), y0 + (y - p) * (y1 - y0) / (q - p))

    def axes(self, xt, yt, xword, yword="", over=0.1, xname=None, yname=None):
        c, (x0, y0, x1, y1) = self.c, self.box
        c.path([(x0, y0), (x1 + over, y0)], color="ink", width=0.8, arrow="->")
        c.path([(x0, y0), (x0, y1 + over)], color="ink", width=0.8, arrow="->")
        for v in xt:
            p = self(v, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.045), color="ink", width=0.8)
            c.text((p[0], p[1] - 0.13), (xname or str)(v))
        for v in yt:
            p = self(self.xr[0], v)
            c.segment(p, (p[0] - 0.045, p[1]), color="ink", width=0.8)
            c.text((p[0] - 0.05, p[1]), (yname or str)(v), pos="left")
        say(c, (x0 + x1) / 2, y0 - 0.33, xword)
        if yword:
            say(c, x0 - 0.1, y1 + over + 0.12, yword, pos="right")

    def line(self, xs, ys, **kw):
        self.c.path([self(x, y) for x, y in zip(xs, ys, strict=True)], **kw)


def meals():
    """The summary of data/A2/meal-curves: meal -> columns of minute, mean, lower quartile, upper quartile."""
    out = {}
    with open(os.path.join(ROOT, "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "meal-curves", "extract", "meal-curves.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["meal"], []).append([float(r[k]) for k in ("minute", "mean_mmol_l", "lower_quartile_mmol_l", "upper_quartile_mmol_l")])
    return {k: np.array(v) for k, v in out.items()}


def log10(x):
    return math.log10(x)
