"""Helpers shared by the figures of L1, Chapter 8, "Competition".

A drawing is made in inches. Semibalanus, the stronger barnacle, is white and Chthamalus is grey in each figure of the
chapter. Plants are green. A solid arrow goes from the eaten to the eater, a dashed arrow with a sign is an influence."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", CODE)

LINE = 0.165                       # the distance of two lines of a label, in inches
STRONG = "white"                   # Semibalanus
WEAK = tint("ink", 0.55)           # Chthamalus
ROCK = tint("muted", 0.72)
SEA = tint("water", 0.80)
FUR = tint("membrane", 0.60)
GREEN = "plastid"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def lead(c, *pts, width=0.6):
    """A thin line from a label to its thing."""
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


def sea(c, x0, x1, y, high=0.035, waves=6, color="muted", width=1.0):
    """The surface of the sea as a wavy line."""
    x = np.linspace(x0, x1, 40 * waves // 4)
    c.path(np.stack([x, y + high * np.sin((x - x0) / (x1 - x0) * 2 * math.pi * waves)], axis=1), color=color, width=width)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06), box=None):
    """The axes of a plot in the units of the data, with names in words; box places them in a drawing."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    f = ph.Frame(c, xr, yr, box=box)
    b = box or (x0, y0, x1, y1)
    ox, oy = over[0] * (b[2] - b[0]), over[1] * (b[3] - b[1])
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels, grid=False, over=(ox, oy))
    if xname:
        c.text(((b[0] + b[2]) / 2, b[1]), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((b[0], b[3] + oy), yname, pos="above right", gap=2, color="mutedtext")
    return f


def slab(c, x0, x1, y0, y1, fill, edge="ink", width=0.7):
    """An upright bar from y0 to y1."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width)


def rows(data_set, table):
    """The rows of a table of a data set of this volume."""
    with open(os.path.join(DATA, data_set, "extract", table + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------ barnacles
def barnacle(c, x, y, s, fill=STRONG, angle=0.0, width=0.8, high=1.0):
    """An acorn barnacle from the side; (x, y) is the middle of its base and s is its width."""
    def p(pts):
        return at([(a, b * high) for a, b in pts], x, y, s, angle)
    c.polygon(p([(-0.5, 0), (-0.40, 0.18), (-0.19, 0.46), (0.19, 0.46), (0.40, 0.18), (0.5, 0)]), fill=fill, color="ink", width=width)
    for q in ([(-0.24, 0), (-0.09, 0.46)], [(0.24, 0), (0.09, 0.46)], [(-0.19, 0.46), (0, 0.38), (0.19, 0.46)]):
        c.path(p(q), color="ink", width=width * 0.7)


def from_above(c, x, y, r, fill=STRONG, key=0, width=0.7, plates=True):
    """A barnacle seen from above: a ring of plates with a small opening."""
    g = sh.rng("barnacle", key)
    a0 = g.uniform(0, 60)
    out = [polar(x, y, r * g.uniform(0.90, 1.08), a0 + 30 * k) for k in range(12)]
    c.spline(out, closed=True, fill=fill, color="ink", width=width)
    if plates:
        for k in range(6):
            c.segment(polar(x, y, 0.42 * r, a0 + 60 * k), polar(x, y, 0.90 * r, a0 + 60 * k), color="ink", width=width * 0.6)
    t = math.radians(a0)
    c.polygon([(x + r * (u * math.cos(t) - v * math.sin(t)), y + r * (u * math.sin(t) + v * math.cos(t)))
               for u, v in ((0.40, 0), (0, 0.24), (-0.40, 0), (0, -0.24))], fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ algae and water
def star(c, x, y, long, n=8, turn=10.0, width=0.7, fill=tint("plastid", 0.45)):
    """Asterionella: n thin cells joined at one point, each `long` in length and wider at both ends."""
    for k in range(n):
        out = [(0.02, 0.022), (0.10, 0.036), (0.30, 0.018), (0.80, 0.016), (0.95, 0.026), (1.0, 0.0)]
        pts = out + [(a, -b) for a, b in out[-2::-1]]
        c.polygon(at(pts, x, y, long, turn + 360 / n * k), fill=fill, color="ink", width=width)


def needle(c, x, y, long, angle=90.0, width=0.7, fill=tint("plastid", 0.45)):
    """Synedra: one long needle, slightly wider in the middle; (x, y) is its middle."""
    up = [(-0.5, 0.0), (-0.48, 0.010), (-0.30, 0.013), (0.0, 0.020), (0.30, 0.013), (0.48, 0.010), (0.5, 0.0)]
    c.polygon(at(up + [(a, -b) for a, b in up[-2:0:-1]], x, y, long, angle), fill=fill, color="ink", width=width)


def cup(c, x, y, wide, high, level=0.8, width=1.0):
    """A straight glass with water; (x, y) is the middle of its floor."""
    a = wide / 2
    c.polygon([(x - a, y), (x + a, y), (x + a, y + level * high), (x - a, y + level * high)], fill=SEA, color=None)
    c.path([(x - a, y + high), (x - a, y), (x + a, y), (x + a, y + high)], color="ink", width=width)


# ------------------------------------------------------------------------------------------------ tree and birds
def spruce(c, x, y, half, high, fills, width=0.6, trunk=0.10):
    """A spruce in layers from the top down, one for each fill; (x, y) is on the ground, high is without the trunk."""
    n = len(fills)
    h = high / n
    c.polygon([(x - 0.05 * high ** 0.5, y), (x + 0.05 * high ** 0.5, y), (x + 0.03, y + trunk + h), (x - 0.03, y + trunk + h)], fill=tint("membrane", 0.35), color="ink", width=width)
    for k in range(n - 1, -1, -1):
        top = y + trunk + (n - k) * h
        wt, wb = half * (0.0 if k == 0 else (k + 0.05) / n), half * (k + 1.0) / n + 0.02
        bot = top - h
        teeth = [(x + wb * (1 - 2 * i / 8), bot + (0.0 if i % 2 == 0 else 0.13 * h)) for i in range(9)]
        c.polygon([(x - wt, top), (x + wt, top), *teeth], fill=fills[k], color="ink", width=width)


def bird(c, x, y, s, fill=FUR, mirror=False, width=0.7):
    """A small songbird from the side, looking to the right; (x, y) is under its feet and s is its length."""
    def p(pts):
        return at(pts, x, y, s, 0.0, mirror)
    for u in (0.0, 0.08):
        c.segment(*p([(u, 0.12), (u + 0.02, 0.0)]), color="ink", width=width)
    c.polygon(p([(-0.20, 0.26), (-0.56, 0.20), (-0.54, 0.12), (-0.18, 0.15)]), fill=fill, color="ink", width=width)
    c.spline(p([(0.40, 0.44), (0.32, 0.55), (0.18, 0.54), (0.04, 0.42), (-0.18, 0.30), (-0.26, 0.20), (-0.08, 0.09), (0.12, 0.09), (0.28, 0.20), (0.34, 0.34)]), closed=True, fill=fill, color="ink", width=width)
    c.polygon(p([(0.375, 0.49), (0.52, 0.44), (0.385, 0.41)]), fill="ink", color=None)
    c.spline(p([(0.12, 0.34), (-0.04, 0.18), (-0.30, 0.17)]), color="ink", width=width)
    c.circle(p([(0.29, 0.465)])[0], 0.022 * s, fill="ink", color=None, n=12)


# ------------------------------------------------------------------------------------------------ rodents, ant and plants
def rodent(c, x, y, s, fill=FUR, width=0.8, mirror=False):
    """A mouse from the side, looking to the right; (x, y) is on the ground under its middle, s the length without tail."""
    def p(pts):
        return at(pts, x, y, s, 0.0, mirror)
    c.spline(p([(-0.44, 0.10), (-0.70, 0.04), (-0.95, 0.14), (-1.10, 0.10)]), color="ink", width=width * 1.5, cap="round")
    c.spline(p([(0.52, 0.18), (0.40, 0.33), (0.24, 0.38), (0.08, 0.42), (-0.20, 0.46), (-0.42, 0.34), (-0.48, 0.14), (-0.34, 0.04), (0.0, 0.03), (0.28, 0.07), (0.44, 0.11)]), closed=True, fill=fill, color="ink", width=width)
    c.circle(p([(0.20, 0.42)])[0], 0.085 * s, fill=fill, color="ink", width=width, n=24)
    c.circle(p([(0.38, 0.25)])[0], 0.024 * s, fill="ink", color=None, n=12)
    for u in (-0.26, 0.16):
        c.path(p([(u, 0.05), (u + 0.02, 0.0), (u + 0.13, 0.0)]), color="ink", width=width * 1.6)


def ant(c, x, y, s, width=0.8):
    """An ant from above, the head to the right, s long."""
    for q, e in ((0.14, 0.30), (0.05, -0.02), (-0.03, -0.30)):
        for m in (-1, 1):
            c.path(at([(q, 0.04 * m), (q + e * 0.45, 0.24 * m), (q + e, 0.36 * m)], x, y, s), color="ink", width=width)
    for m in (-1, 1):
        c.path(at([(0.42, 0.05 * m), (0.52, 0.18 * m), (0.70, 0.16 * m)], x, y, s), color="ink", width=width * 0.8)
    for u, a, b in ((-0.32, 0.21, 0.14), (0.05, 0.16, 0.075), (-0.12, 0.045, 0.045), (0.33, 0.12, 0.11)):
        c.polygon(at(oval(u, 0, a, b), x, y, s), fill="ink", color=None)


def squirrel(c, x, y, s, fill, width=0.7, mirror=False):
    """A squirrel that sits, looking to the right; (x, y) is on the ground and s is its height."""
    def p(pts):
        return at(pts, x, y, s, 0.0, mirror)
    c.spline(p([(-0.24, 0.05), (-0.5, 0.1), (-0.62, 0.42), (-0.5, 0.78), (-0.24, 0.92), (-0.12, 0.8), (-0.3, 0.66), (-0.36, 0.42), (-0.26, 0.22)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(-0.26, 0.02), (-0.28, 0.26), (-0.1, 0.46), (0.1, 0.56), (0.2, 0.42), (0.16, 0.2), (0.14, 0.02)]), closed=True, fill=fill, color="ink", width=width)
    c.spline(p([(0.08, 0.5), (0.1, 0.7), (0.26, 0.76), (0.42, 0.62), (0.36, 0.5), (0.2, 0.46)]), closed=True, fill=fill, color="ink", width=width)
    c.polygon(p([(0.12, 0.7), (0.12, 0.88), (0.22, 0.74)]), fill=fill, color="ink", width=width)
    c.path(p([(0.14, 0.36), (0.32, 0.38), (0.36, 0.46)]), color="ink", width=width * 1.6)
    c.path(p([(-0.1, 0.03), (0.26, 0.02)]), color="ink", width=width * 2.2)
    c.circle(p([(0.27, 0.65)])[0], 0.026 * s, fill="ink", color=None, n=12)


def herb(c, x, y, s, big=True, width=0.9):
    """A small desert plant with a few large seeds or with many small ones; s is its height."""
    stems = ((0.0, 1.0), (-0.34, 0.80), (0.34, 0.80))
    for k, (u, v) in enumerate(stems):
        c.spline(at([(0, 0), (u * 0.35, v * 0.5), (u, v)], x, y, s), color=GREEN, width=width * 1.5)
        for a, b, m in ((0.30, 0.42, -1), (0.55, 0.62, 1)):
            q = at([(u * a, v * b)], x, y, s)[0]
            c.polygon(at(oval(0.11, 0, 0.12, 0.045), *q, s, 35 if m > 0 else 145), fill=tint(GREEN, 0.35), color=GREEN, width=0.5)
        if big:
            c.polygon(at(oval(u, v + 0.06, 0.075, 0.10), x, y, s), fill=tint("membrane", 0.20), color="ink", width=0.7)
        else:
            for a in range(7):
                q = polar(u, v + 0.05, 0.075 if a else 0.0, 60 * a)
                c.polygon(at(oval(*q, 0.026, 0.030, n=10), x, y, s), fill=tint("membrane", 0.20), color="ink", width=0.4)


def sign(c, x, y, words, r=0.095):
    """A sign of an influence, plus or minus, in a small white disc."""
    c.circle((x, y), r, fill="white", color="ink", width=0.7)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="ink", width=1.2)
    if words == "+":
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color="ink", width=1.2)


def germ(c, x, y, r):
    """A virus as a small brick with bumps, much too large."""
    for k in range(12):
        q = polar(x, y, r * 1.12, 30 * k)
        c.circle(q, 0.14 * r, fill="accent", color=None, n=12)
    c.circle((x, y), r, fill=tint("accent", 0.55), color="ink", width=0.8)
