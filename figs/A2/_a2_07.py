"""Helpers shared by the figures of A2, Chapter 7, "Senses in outline". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A2"
GREY = tint("ink", 0.42)
MID = tint("ink", 0.68)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
FLUID = tint("water", 0.70)
SKIN = tint("membrane", 0.93)
BONE = tint("membrane", 0.80)
NERVE = tint("wall", 0.55)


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


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def arc(x, y, r, a0, a1, n=40):
    """Points on a circle from the angle a0 to a1, in degrees."""
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


def strokes(c, xs, y, h, color="accent", width=1.3):
    """Impulses: upright strokes of one height on a thin line."""
    for x in xs:
        c.segment((x, y), (x, y + h), color=color, width=width)


def train(x0, x1, n, extra=1.6, fade=0.18):
    """n places between x0 and x1 that stand closest at the start. The rate falls to a steady value with a time constant of `fade` of the length."""
    t = np.linspace(0, 1, 2000)
    k = t + extra * fade * (1 - np.exp(-t / fade))
    return x0 + (x1 - x0) * np.interp((np.arange(n) + 0.35) / n * k[-1], k, t)


def spiral(x, y, r, turns=2.5, start=200.0, n=140, end=0.10):
    """The middle line of a snail, from the mouth inwards."""
    t = np.linspace(0, 1, n)
    a = np.radians(start) - 2 * math.pi * turns * t
    q = r * (1 - (1 - end) * t ** 0.85)
    return np.stack([x + q * np.cos(a), y + q * np.sin(a)], axis=1)


def snail(c, x, y, r, turns=2.5, start=200.0, thick=None, edge="ink"):
    """A rolled tube with fluid. r is the radius of the middle line at the mouth."""
    p = spiral(x, y, r, turns, start)
    v = (thick or r * 0.30) * np.linspace(1, 0.55, len(p))
    for k in range(len(p) - 14, -1, -13):
        q = p[k:k + 15]
        c.polygon(sh.tube(q, v[k:k + len(q)]), fill=FLUID, color=FLUID, width=0.2)
    n = sh.normals(p)
    for m in (1, -1):
        c.path(p + m * (v / 2)[:, None] * n, color=edge, width=0.8)
    return p


def eyeball(c, x, y, r):
    """A small eye that looks to the left."""
    c.polygon(oval(x, y, r), fill="white", color="ink", width=0.9)
    c.path([(x - 0.80 * r, y + 0.60 * r), *arc(x - 0.52 * r, y, 0.66 * r, 114, 246, 30), (x - 0.80 * r, y - 0.60 * r)], color="ink", width=0.9)
    c.polygon(oval(x - 0.60 * r, y, 0.17 * r, 0.40 * r), fill=FLUID, color="ink", width=0.7)
    c.path(arc(x, y, 0.90 * r, -118, 118), color="accent", width=1.7)


def finger(c, x, y, s, fill=SKIN):
    """The end of a finger seen from the palm side, with its tip up. s is its width."""
    c.spline([(x - 0.50 * s, y - 0.95 * s), (x - 0.50 * s, y), (x - 0.36 * s, y + 0.40 * s), (x, y + 0.58 * s), (x + 0.36 * s, y + 0.40 * s), (x + 0.50 * s, y), (x + 0.50 * s, y - 0.95 * s)], fill=fill, color="ink", width=0.9)
    for k in (0.12, 0.22, 0.32):
        c.spline([(x - k * s, y - 0.28 * s), (x - k * s, y + 0.02 * s), (x, y + (k + 0.04) * s), (x + k * s, y + 0.02 * s), (x + k * s, y - 0.28 * s)], color=GREY, width=0.6)
    c.path([(x - 0.5 * s, y - 0.55 * s), (x + 0.5 * s, y - 0.55 * s)], color=GREY, width=0.6)


def ring(c, x, y, r, lean=0.0, thick=0.15):
    """One canal of balance seen from above, with its flap at the bottom. lean is the place of the free end of the flap to the side, in units of the width of the tube."""
    c.polygon(oval(x, y, r + thick / 2), fill=FLUID, color="ink", width=0.9)
    c.polygon(oval(x, y, r - thick / 2), fill="white", color="ink", width=0.9)
    y0, y1 = y - r - thick / 2 - 0.02, y - r + thick / 2 - 0.015
    b, d = 0.075, lean * thick
    for m in (-1, 0, 1):
        c.spline([(x + m * 0.035, y0 - 0.01), (x + m * 0.035 + 0.12 * d, y0 + 0.05), (x + m * 0.03 + 0.62 * d, y1 - 0.03)], color="ink", width=0.7)
    c.spline([(x - b, y0), (x - b + 0.18 * d, y0 + 0.06), (x - 0.045 + d, y1), (x + 0.045 + d, y1), (x + b + 0.18 * d, y0 + 0.06), (x + b, y0)], fill=SHADE, color="accent", width=1.0)
    c.polygon([(x - 0.12, y0 - 0.035), (x + 0.12, y0 - 0.035), (x + 0.10, y0 + 0.012), (x - 0.10, y0 + 0.012)], fill=GREY, color="ink", width=0.6)


def muscle(c, x, top, long, wide):
    """A small muscle that hangs down from the point (x, top)."""
    y = np.linspace(0, 1, 25)
    v = wide / 2 * (0.16 + 0.84 * np.sin(math.pi * np.clip((y - 0.10) / 0.80, 0, 1)) ** 0.8)
    pts = [*zip(x - v, top - long * y, strict=True), *zip((x + v)[::-1], (top - long * y)[::-1], strict=True)]
    c.polygon(pts, fill=tint("energy", 0.74), color="ink", width=0.9)
    for m in (-0.45, 0.0, 0.45):
        c.path([(x + m * v[k], top - long * y[k]) for k in range(4, 22)], color=tint("energy", 0.30), width=0.5)
