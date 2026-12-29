"""Helpers shared by the figures of P1, Chapter 4, "Growing tips never finish". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
LEAF = tint("plastid", 0.50)
STEM = tint("plastid", 0.72)
SOFT = tint("plastid", 0.86)
YOUNG = "plastid"
WOOD = tint("series2", 0.62)
WATER = tint("water", 0.80)
SOIL = tint("ink", 0.70)
SUGAR = "series2"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, angle=0.0, n=48):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def blade(c, at, angle, long, wide, teeth=0, fill=LEAF, veins=3, width=0.8, peak=0.38, stalk=0.0, edge="ink", rib=True):
    """A flat leaf from its base at `at`, `long` by `wide`, with `teeth` coarse teeth on each side and a stalk in front of it."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    at = np.asarray(at, float)
    if stalk:
        c.path([at, at + d * stalk], color="ink", width=1.4)
        at = at + d * stalk
    t = np.linspace(0, 1, 97)
    p = math.log(0.5) / math.log(peak)
    h = np.sin(math.pi * t**p) ** 0.85 * wide / 2
    if teeth:
        saw = (t * teeth * 1.35) % 1.0
        h = h * (1 - 0.20 * saw * (t > 0.26) * (t < 0.98))
    out = np.vstack([np.stack([t * long, h], 1), np.stack([t * long, -h], 1)[::-1][1:-1]])
    c.polygon(sh.place(out, at, angle), fill=fill, color=edge, width=width)
    if rib:
        c.path(sh.place([(0, 0), (long * 0.93, 0)], at, angle), color=edge, width=0.5)
    for k in range(veins):
        u = 0.06 + 0.70 * k / max(veins, 1)
        v = min(u + 0.20, 0.92)
        y = float(np.interp(v, t, h)) * 0.80
        for m in (1, -1):
            c.path(sh.place([(u * long, 0), (v * long, m * y)], at, angle), color=edge, width=0.35)


def stalked(c, at, tip, wide, **kw):
    """A leaf given by its base and its tip."""
    v = np.subtract(tip, at)
    blade(c, at, math.degrees(math.atan2(v[1], v[0])), float(np.hypot(*v)), wide, **kw)


def rod(c, pts, wide, fill=STEM, width=0.9, n=60):
    """A stem or a root along the points."""
    p = sh.resample(sh.spline(pts, 16), n=n)
    c.polygon(sh.tube(p, wide), fill=fill, color="ink", width=width)
    return p


def bud(c, x, y, s, angle=90.0, fill=YOUNG):
    """A small closed bud, s long."""
    c.polygon(sh.place(sh.spline([(0, 0.16), (0.35, 0.34), (0.75, 0.20), (1.0, 0.0), (0.75, -0.20), (0.35, -0.34), (0, -0.16)], 6), (x, y), angle, s), fill=fill, color="ink", width=0.7)


def leafy(c, x, y, s, angle=90.0, pairs=2, teeth=0):
    """A young shoot with small leaves, s long, from (x, y)."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    o = np.array([x, y])
    c.path([o, o + d * s * 0.8], color="ink", width=2.8)
    c.path([o, o + d * s * 0.8], color=LEAF, width=1.6)
    for k in range(pairs):
        q = o + d * s * (0.35 + 0.40 * k / max(pairs - 1, 1))
        for m in (1, -1):
            blade(c, q, angle + m * (52 - 14 * k), s * (0.62 - 0.12 * k), s * 0.27, teeth=teeth, veins=0, width=0.7)
    bud(c, *(o + d * s * 0.78), s * 0.24, angle)


def glass(c, x0, x1, y0, y1, level):
    """A glass of water."""
    c.polygon([(x0 + 0.05, y0 + 0.03), (x1 - 0.05, y0 + 0.03), (x1 - 0.015, level), (x0 + 0.015, level)], fill=WATER, color=None)
    c.path([(x0, y1), (x0 + 0.05, y0), (x1 - 0.05, y0), (x1, y1)], color="ink", width=1.3)
    c.path([(x0 + 0.015, level), (x1 - 0.015, level)], color="water", width=1.0)


def florets(count, turn, c=1.0):
    """The places of a head by the rule of Vogel: floret n at c times the root of n, and n turns of the angle."""
    n = np.arange(1, count + 1)
    a = np.radians(n * turn)
    r = c * np.sqrt(n)
    return np.stack([r * np.cos(a), r * np.sin(a)], 1)


def dome(c, x, y, s, fill=SOFT):
    """A shoot tip cut lengthwise in outline: a dome between two young leaves. s is the width of the stem below."""
    q = lambda p: sh.place(p, (x, y), 0, s)
    c.polygon(q(np.vstack([sh.spline([(-0.62, -0.95), (-0.52, -0.40), (-0.36, 0.0), (-0.22, 0.17), (0.0, 0.24), (0.22, 0.17), (0.36, 0.0), (0.52, -0.40), (0.62, -0.95)], 8)])), fill=fill, color="ink", width=0.9)
    for m in (1, -1):
        c.polygon(q(sh.spline([(m * 0.30, 0.06), (m * 0.30, 0.45), (m * 0.20, 0.92), (m * 0.42, 0.62), (m * 0.52, 0.22), (m * 0.46, -0.16)], 8)), fill=LEAF, color="ink", width=0.9)
