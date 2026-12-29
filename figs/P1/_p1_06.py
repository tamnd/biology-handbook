"""Helpers shared by the figures of P1, Chapter 6, "Stems carry and lift". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
XYLEM = tint("series1", 0.50)
WOOD = tint("series1", 0.80)
PHLOEM = tint("series2", 0.50)
BAST = tint("series2", 0.72)
GREEN = tint("plastid", 0.45)
SOFT = tint("plastid", 0.84)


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


def ring_points(x, y, r, a0, a1, n=40):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


def leaf(c, x, y, s, angle, fill=GREEN, edge="ink", width=0.7, veins=True):
    """A leaf of the length s whose stalk starts at (x, y) and which points in the direction angle."""
    p = sh.spline([(0.12, 0.0), (0.32, 0.20), (0.62, 0.19), (1.0, 0.0), (0.62, -0.19), (0.32, -0.20)], 8, closed=True)
    q = lambda v: sh.place(v, (x, y), angle, s)
    c.path(q([(0.0, 0.0), (0.2, 0.0)]), color=edge, width=width + 0.4)
    c.polygon(q(p), fill=fill, color=edge, width=width)
    if veins:
        c.path(q([(0.14, 0.0), (0.92, 0.0)]), color=edge, width=0.5)
        for u in (0.32, 0.5, 0.68):
            for m in (1, -1):
                c.path(q([(u, 0), (u + 0.13, m * 0.11)]), color=edge, width=0.35)


def child(c, x, y, h, face=-1, fill=GREY, arm=None):
    """A child from the side with a school bag, h high, with the feet at (x, y). face = -1 looks to the left."""
    q = lambda pts: np.array(pts, float) * [-face * h, h] + [x, y]
    # coordinates for a child who looks to the left
    for a, b in ((-0.045, 0.0), (0.05, 0.015)):
        c.polygon(q([(a - 0.035, 0.40), (a + 0.045, 0.40), (a + 0.035, 0.03 + b), (a - 0.03, 0.03 + b)]), fill=tint("ink", 0.62), color="ink", width=0.6)
        c.polygon(q([(a - 0.085, b), (a + 0.04, b), (a + 0.04, 0.045 + b), (a - 0.03, 0.05 + b)]), fill="ink", color="ink", width=0.5)
    c.polygon(q(sh.spline([(0.06, 0.70), (0.17, 0.70), (0.20, 0.58), (0.18, 0.43), (0.07, 0.43)], 6, closed=True)), fill=tint("ink", 0.25), color="ink", width=0.7)
    c.polygon(q(sh.spline([(-0.07, 0.72), (0.0, 0.75), (0.07, 0.72), (0.10, 0.56), (0.10, 0.37), (0.0, 0.355), (-0.10, 0.37), (-0.10, 0.55)], 6, closed=True)), fill=PALE, color="ink", width=0.8)
    c.spline(q([(0.04, 0.735), (0.005, 0.66), (0.03, 0.53), (0.085, 0.47)]), color=tint("ink", 0.25), width=2.4)
    c.polygon(q([(-0.02, 0.74), (0.045, 0.74), (0.045, 0.80), (-0.02, 0.80)]), fill="white", color="ink", width=0.6)
    c.polygon(q(sh.spline([(0.0, 0.775), (-0.075, 0.785), (-0.093, 0.83), (-0.115, 0.855), (-0.095, 0.875), (-0.09, 0.93), (0.0, 0.985), (0.09, 0.94), (0.10, 0.86), (0.07, 0.80)], 6, closed=True)), fill="white", color="ink", width=0.8)
    c.polygon(q(sh.spline([(-0.10, 0.915), (-0.05, 0.985), (0.03, 1.0), (0.11, 0.95), (0.125, 0.86), (0.09, 0.79), (0.055, 0.82), (0.045, 0.89), (-0.02, 0.92)], 6, closed=True)), fill="ink", color="ink", width=0.5)
    c.circle(q([(-0.055, 0.875)])[0], 0.0095 * h, fill="ink", color=None)


def strand(c, x, y, s, out, xy=XYLEM, ph=PHLOEM, dots=True):
    """A strand s long and 0.7 s wide at (x, y). out is the direction (degrees) towards the skin: phloem lies there, xylem on the other side."""
    q = lambda v: sh.place(v, (x, y), out, s)
    body = sh.blob(0.5, 0.34, rough=0, n=40)
    c.polygon(q(body), fill=xy, color="ink", width=0.5)
    cap = body[body[:, 0] >= 0.10]
    a = np.arctan2(cap[:, 1], cap[:, 0])
    c.polygon(q(cap[np.argsort(a)]), fill=ph, color="ink", width=0.5)
    if dots:
        for p in q([(-0.32, 0.0), (-0.08, 0.15), (-0.08, -0.15)]):
            c.circle(p, 0.075 * s, n=24, fill="ink", color=None)
        for p in q([(0.21, 0.13), (0.21, -0.13), (0.36, 0.0)]):
            c.circle(p, 0.060 * s, n=24, fill="white", color=None)


def fork(c, x, y, r):
    """The root under a small stem: three thin lines."""
    for dx, dy in ((-0.6, -0.8), (0.05, -1.0), (0.62, -0.75)):
        c.spline([(x, y), (x + 0.35 * dx * r, y + 0.55 * dy * r), (x + dx * r, y + dy * r)], color="ink", width=0.9, cap="round")


def hatch_band(c, x0, x1, y0, y1, step=0.05, color="ink", width=0.7):
    """Slanting lines inside a box, clipped at its edges."""
    h = y1 - y0
    u = x0 - h
    while u < x1:
        a, b = max(u, x0), min(u + h, x1)
        if b > a:
            c.path([(a, y0 + a - u), (b, y0 + b - u)], color=color, width=width)
        u += step


def hatch_ring(c, x, y, r0, r1, n=40, color="ink", width=0.7, skew=10):
    """Short slanting lines between two circles: the sign of the cambium."""
    for a in np.linspace(0, 360, n, endpoint=False):
        p, q = math.radians(a), math.radians(a + skew)
        c.path([(x + r0 * math.cos(p), y + r0 * math.sin(p)), (x + r1 * math.cos(q), y + r1 * math.sin(q))], color=color, width=width)


def tree(c, x, y, h, trunk, crown, base=0.34, fill=GREEN, seed=0):
    """A small tree: the foot at (x, y), the height h, half of the crown width `crown`; the crown starts at the part `base` of the height."""
    c.polygon([(x - trunk * 0.62, y), (x + trunk * 0.62, y), (x + trunk * 0.36, y + 0.7 * h), (x - trunk * 0.36, y + 0.7 * h)], fill=GREY, color="ink", width=0.7)
    from bhb.figlib.bio.shape import rng
    b = sh.blob(crown, h * (1 - base) / 2, rough=0.07, rs=rng("tree", seed), n=60, modes=(5, 9)) + [x, y + h * (1 + base) / 2]
    c.polygon(b, fill=fill, color="ink", width=0.7)
