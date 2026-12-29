"""Helpers shared by the figures of B1, Chapter 13, "Living with microbes". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "B1"
GREY = tint("ink", 0.42)
MID = tint("ink", 0.60)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
SOFT = tint("accent", 0.55)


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


def oval(x, y, a, b=0.0, n=120):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def rod(c, x, y, long, wide, angle=0.0, fill="accent", color=None, width=0.5):
    c.polygon(sh.place(sh.capsule(long, wide, 24), (x, y), angle), fill=fill, color=color, width=width)


def snake(c, x, y, s, angle=0.0, color=GREY, width=1.6):
    t = np.linspace(-0.5, 0.5, 21)
    c.path(sh.place(np.stack([t, 0.13 * np.sin(t * 4 * math.pi)], axis=1), (x, y), angle, s), color=color, width=width)


# ------------------------------------------------------------------------------------------------ animals
def squid(c, x, y, s, fill=SOFT, edge="ink", flip=False, detail=True, angle=0.0):
    """A bobtail squid from the side, with its arms at the right."""
    q = put(x, y, s, flip, angle)
    lw = 0.9 if detail else 0.4
    for k, (u, v, a) in enumerate([(0.30, 0.02, 0.10), (0.31, -0.03, 0.02), (0.30, -0.08, -0.07), (0.27, -0.12, -0.15), (0.23, -0.14, -0.20)]):
        p = sh.spline([(u, v), (u + 0.13, v + a * 0.55), (u + 0.20 - 0.01 * k, v + a - 0.03), (u + 0.25 - 0.02 * k, v + a - 0.01)], 8)
        c.polygon(q(sh.tube(p, np.linspace(0.065, 0.014, len(p)))), fill=fill, color=edge, width=lw * 0.7)
    c.polygon(q(oval(-0.16, 0.0, 0.30, 0.215)), fill=fill, color=edge, width=lw)
    c.polygon(q(oval(0.19, 0.0, 0.165, 0.165)), fill=fill, color=edge, width=lw)
    if detail:
        c.spline(q([(0.10, 0.175), (0.075, 0.06), (0.07, -0.06), (0.10, -0.17)]), color=edge, width=0.7)
    c.polygon(q(sh.spline([(-0.14, 0.09), (-0.26, 0.17), (-0.40, 0.13), (-0.40, 0.00), (-0.27, -0.05), (-0.15, -0.01)], 8, closed=True)), fill=tint("accent", 0.72) if detail else fill, color=edge if detail else "white", width=lw * 0.8)
    c.polygon(q(oval(0.22, 0.04, 0.075, 0.078)), fill="white", color=edge, width=lw * 0.8)
    c.polygon(q(oval(0.225, 0.035, 0.045, 0.030)), fill="ink", color=None)


def aphid(c, x, y, s, fill=SOFT, edge="ink", flip=False, detail=True):
    """An aphid from the side, with its head at the left and its feet on the line y - 0.27 s."""
    q = put(x, y, s, flip)
    lw = 0.9 if detail else 0.5
    foot = -0.27
    for a, k, f in ((-0.17, -0.27, -0.36), (-0.04, -0.03, -0.09), (0.10, 0.30, 0.40)):
        c.path(q([(a, -0.10), (k, -0.02 if f != -0.09 else -0.16), (f, foot)]), color=edge, width=lw)
    c.path(q([(-0.28, 0.06), (-0.33, 0.21), (-0.10, 0.27), (0.12, 0.25)]), color=edge, width=lw * 0.8)
    c.path(q([(-0.30, -0.06), (-0.26, foot)]), color=edge, width=lw * 1.3)
    c.path(q([(0.24, 0.13), (0.37, 0.26)]), color=edge, width=lw * 1.8)
    c.polygon(q(sh.spline([(-0.36, 0.0), (-0.31, 0.075), (-0.20, 0.10), (-0.02, 0.17), (0.18, 0.19), (0.34, 0.10), (0.44, 0.0), (0.33, -0.10), (0.12, -0.15), (-0.12, -0.12), (-0.30, -0.075)], 8, closed=True)), fill=fill, color=edge, width=lw)
    c.polygon(q(oval(-0.285, 0.03, 0.025, 0.025, 20)), fill="ink", color=None)
    if detail:
        for u, a, b in ((-0.20, 0.095, -0.10), (0.02, 0.175, -0.14), (0.14, 0.185, -0.148), (0.25, 0.155, -0.13)):
            c.spline(q([(u, a), (u + 0.025, (a + b) / 2), (u, b)]), color=edge, width=0.45)


def mouse(c, x, y, s, fill=PALE, edge="ink", flip=False, lw=0.9):
    q = put(x, y, s, flip)
    c.spline(q([(-0.30, -0.10), (-0.45, -0.13), (-0.55, -0.04), (-0.68, -0.08)]), color=edge, width=lw * 1.2)
    c.polygon(q(sh.spline([(0.46, -0.05), (0.38, 0.04), (0.27, 0.10), (0.10, 0.14), (-0.12, 0.17), (-0.30, 0.09), (-0.35, -0.06), (-0.27, -0.15), (0.0, -0.16), (0.25, -0.15), (0.40, -0.11)], 8, closed=True)), fill=fill, color=edge, width=lw)
    c.polygon(q(oval(0.20, 0.14, 0.065, 0.075, 28)), fill="white", color=edge, width=lw * 0.8)
    c.polygon(q(oval(0.33, 0.015, 0.018, 0.018, 16)), fill="ink", color=None)
    for u in (-0.20, 0.16):
        c.path(q([(u, -0.15), (u + 0.07, -0.19)]), color=edge, width=lw * 1.4)


def person_dot(c, x, y, s, color=GREY):
    """A small standing person."""
    c.circle((x, y + 0.36 * s), 0.13 * s, fill=color, color=None)
    c.polygon(sh.spline([(x - 0.17 * s, y + 0.12 * s), (x, y + 0.20 * s), (x + 0.17 * s, y + 0.12 * s), (x + 0.12 * s, y - 0.45 * s), (x - 0.12 * s, y - 0.45 * s)], 6, closed=True), fill=color, color=None)


def in_bed(c, x, y, s):
    """A person in bed, with the head at the right."""
    q = put(x, y, s)
    c.path(q([(-0.52, -0.24), (-0.52, 0.02)]), color="ink", width=1.6)
    c.path(q([(0.52, -0.24), (0.52, 0.18)]), color="ink", width=1.6)
    c.polygon(q([(-0.52, -0.16), (0.52, -0.16), (0.52, -0.06), (-0.52, -0.06)]), fill="white", color="ink", width=0.8)
    c.polygon(q(oval(0.36, -0.01, 0.13, 0.055)), fill="white", color="ink", width=0.7)
    c.polygon(q(oval(0.34, 0.08, 0.085, 0.085)), fill=GREY, color=None)
    c.polygon(q(sh.spline([(-0.50, -0.06), (-0.46, 0.06), (-0.30, 0.05), (0.0, 0.10), (0.20, 0.10), (0.26, 0.02), (0.24, -0.06)], 6)), fill=PALE, color="ink", width=0.8)


def dish(c, x, y, r, seed="dish", n=11, color="accent"):
    c.polygon(oval(x, y, r, r * 0.78), fill="white", color="ink", width=0.9)
    rs = sh.rng("b1-13", seed)
    pts = []
    while len(pts) < n:
        a, u = rs.uniform(0, 2 * math.pi), rs.uniform(0, 0.72) ** 0.5 * r * 0.92
        p = np.array([x + u * math.cos(a), y + 0.75 * u * math.sin(a)])
        if all(np.hypot(*(p - q)) > 0.30 * r for q in pts):
            pts.append(p)
            rod(c, *p, 0.30 * r, 0.12 * r, rs.uniform(0, 180), fill=color)
