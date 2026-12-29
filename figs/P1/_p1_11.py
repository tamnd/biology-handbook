"""Helpers shared by the figures of P1, Chapter 11, "Seeds wait and fruits travel". One unit of a drawing is one inch on the page."""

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
SOIL = tint("ink", 0.70)
SAND = tint("series2", 0.84)
COAT = tint("series2", 0.45)
HUSK = tint("series2", 0.68)
SHELL = tint("ink", 0.25)
STORE = tint("series2", 0.90)
WATER = tint("water", 0.80)
YOUNG = tint("plastid", 0.25)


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


def put(x, y, s, angle=0.0, flip=False):
    """A function that places points of a drawing of the length 1 at (x, y) with the length s."""
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def rod(c, pts, wide, fill=STEM, width=0.9, taper=False, n=60):
    """A stem or a root along the points."""
    p = sh.resample(sh.spline(pts, 16), n=n)
    v = wide * np.linspace(1, 0.25, n) if taper else wide
    c.polygon(sh.tube(p, v), fill=fill, color="ink", width=width)
    return p


def blade(c, at, angle, long, wide, fill=LEAF, veins=3, width=0.8, peak=0.38, stalk=0.0):
    """A flat leaf from its base at `at`, `long` by `wide`, with a stalk in front of it."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    at = np.asarray(at, float)
    if stalk:
        c.path([at, at + d * stalk], color="ink", width=1.3)
        at = at + d * stalk
    t = np.linspace(0, 1, 65)
    p = math.log(0.5) / math.log(peak)
    h = np.sin(math.pi * t**p) ** 0.85 * wide / 2
    out = np.vstack([np.stack([t * long, h], 1), np.stack([t * long, -h], 1)[::-1][1:-1]])
    c.polygon(sh.place(out, at, angle), fill=fill, color="ink", width=width)
    c.path(sh.place([(0, 0), (long * 0.93, 0)], at, angle), color="ink", width=0.5)
    for k in range(veins):
        u = 0.06 + 0.70 * k / max(veins, 1)
        v = min(u + 0.20, 0.92)
        y = float(np.interp(v, t, h)) * 0.80
        for m in (1, -1):
            c.path(sh.place([(u * long, 0), (v * long, m * y)], at, angle), color="ink", width=0.35)


BEAN = [(-0.50, 0.02), (-0.42, 0.22), (-0.15, 0.31), (0.18, 0.31), (0.43, 0.20), (0.50, 0.0), (0.42, -0.21), (0.20, -0.27), (0.0, -0.21), (-0.20, -0.27), (-0.42, -0.21)]


def bean_line(s=1.0):
    """The outline of a bean seed, s long, with the hollow side down."""
    return sh.spline(BEAN, 8, closed=True) * s


def bean(c, x, y, s, angle=0.0, flip=False, fill=COAT, hilum=True, width=0.9):
    q = put(x, y, s, angle, flip)
    c.polygon(q(bean_line()), fill=fill, color="ink", width=width)
    if hilum:
        c.polygon(q(sh.blob(0.10, 0.035, rough=0, n=24) + [0.0, -0.185]), fill="white", color="ink", width=0.6)


def coconut(c, x, y, s, angle=0.0, flip=False, fill=HUSK, streaks=True, width=1.1):
    """A whole coconut in its husk, s long, with the end of the stalk at the right."""
    q = put(x, y, s, angle, flip)
    c.polygon(q(nut_line()), fill=fill, color="ink", width=width)
    if streaks:
        for v in (-0.24, -0.08, 0.10, 0.25):
            c.spline(q([(-0.36, v * 0.62), (0.0, v * 1.05), (0.33, v * 0.72)]), color=GREY, width=0.6)
        c.polygon(q(sh.blob(0.045, 0.10, rough=0, n=20) + [0.485, 0.0]), fill=GREY, color="ink", width=0.7)


def nut_line(grow=0.0):
    p = sh.spline([(-0.50, 0.0), (-0.40, 0.21), (-0.10, 0.34), (0.22, 0.31), (0.43, 0.17), (0.50, 0.0), (0.43, -0.17), (0.22, -0.31), (-0.10, -0.34), (-0.40, -0.21)], 8, closed=True)
    return p * (1 + grow)


def frond(c, at, tip, sag, long=0.16, n=16, color=LEAF, width=1.3):
    """A palm leaf from `at` to `tip`, bent up by `sag`, with leaflets that hang on both sides."""
    at, tip = np.asarray(at, float), np.asarray(tip, float)
    mid = (at + tip) / 2 + [0, sag]
    p = sh.resample(sh.spline([at, mid, tip], 16), n=n * 2)
    nr = sh.normals(p)
    d = sh.tangents(p)
    for k in range(3, n * 2, 1):
        r = long * (0.45 + 0.55 * math.sin(math.pi * min(k / (n * 1.6), 1)))
        for m in (1, -1):
            v = d[k] * 0.55 + nr[k] * m * 0.75 + np.array([0, -0.45])
            c.path([p[k], p[k] + v / np.hypot(*v) * r], color=color, width=width)
    c.path(p, color="ink", width=0.9)


def samara(c, x, y, s, angle=0.0, flip=False, width=0.8):
    """One half of a maple fruit: a flat seed case at the origin and a wing, s long in all."""
    q = put(x, y, s, angle, flip)
    c.polygon(q(sh.spline([(-0.02, 0.05), (0.20, 0.09), (0.55, 0.16), (0.90, 0.15), (0.99, 0.03), (0.88, -0.09), (0.55, -0.10), (0.25, -0.07), (0.0, -0.07)], 6, closed=True)), fill=FAINT, color="ink", width=width)
    for v, e in ((0.10, 0.90), (0.03, 0.86), (-0.03, 0.76)):
        c.spline(q([(0.16, 0.05), (0.50, v + 0.03), (e, v - 0.02)]), color=GREY, width=0.45)
    c.path(q([(0.05, 0.065), (0.55, 0.155), (0.88, 0.148)]), color="ink", width=1.2)
    c.polygon(q(sh.blob(0.13, 0.095, rough=0, n=28) + [0.04, 0.0]), fill=COAT, color="ink", width=width)


def parachute(c, x, y, s, angle=0.0, bristles=13):
    """A dandelion fruit: a small dry fruit on a long stalk under a disc of bristles, s high, the middle of the disc at the top."""
    q = put(x, y, s, angle)
    c.path(q([(0, 0.30), (0, -0.30)]), color="ink", width=0.7)
    for k in range(bristles):
        a = math.radians(8 + 164 * k / (bristles - 1))
        c.path(q([(0, 0.30), (0.44 * math.cos(a), 0.30 + 0.26 * math.sin(a))]), color="ink", width=0.5)
    c.polygon(q(sh.spline([(0, -0.28), (0.055, -0.36), (0.04, -0.48), (0, -0.56), (-0.04, -0.48), (-0.055, -0.36)], 6, closed=True)), fill=COAT, color="ink", width=0.6)


def acorn(c, x, y, s, angle=0.0):
    q = put(x, y, s, angle)
    c.polygon(q(sh.spline([(-0.24, 0.14), (-0.27, -0.10), (-0.18, -0.36), (0.0, -0.50), (0.18, -0.36), (0.27, -0.10), (0.24, 0.14)], 8)), fill=COAT, color="ink", width=0.9)
    c.polygon(q(sh.spline([(-0.31, 0.10), (-0.27, 0.30), (0.0, 0.39), (0.27, 0.30), (0.31, 0.10), (0.0, 0.05)], 8, closed=True)), fill=GREY, color="ink", width=0.9)
    c.path(q([(0, 0.38), (0.03, 0.54)]), color="ink", width=1.6)
