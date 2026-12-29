"""Helpers shared by the figures of L1, Chapter 3, "Limits".

The canvases of the drawings are in inches. Plants are in the green of the chloroplasts, water is a light tint of the
colour of water, salt water a darker one, and salt is drawn as dark dots."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L1"
LINE = 0.165                        # the distance of two lines of a label, in inches
LEAF = "plastid"
PALE_LEAF = tint("plastid", 0.45)
BARK = tint("membrane", 0.20)
SOIL = tint("membrane", 0.62)
RIVER = tint("water", 0.86)
SALT_WATER = tint("water", 0.55)
GRAIN = tint("accent", 0.55)


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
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


def oval(x, y, a, b=0.0, turn=0.0, n=40):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), turn, 1.0)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


def sun(c, x, y, r=0.1):
    c.circle((x, y), r, fill="white", color="ink", width=0.9)
    for a in range(0, 360, 45):
        c.segment(polar(x, y, 1.35 * r, a), polar(x, y, 1.9 * r, a), color="ink", width=0.8)


def leaf(c, x, y, long, wide, angle, fill=LEAF, width=0.4):
    """A leaf that starts at (x, y) and points in the direction `angle`."""
    m = polar(x, y, long / 2, angle)
    c.polygon(oval(m[0], m[1], long / 2, wide / 2, angle, 16), fill=fill, color="ink", width=width)


def blade(c, x, y, long, angle, bow, width=1.6, color=LEAF):
    """A long grass leaf: up from (x, y), then over to the side."""
    p = polar(x, y, 0.55 * long, angle)
    q = polar(p[0], p[1], 0.45 * long, angle + bow)
    c.spline([(x, y), tuple(p), tuple(q)], color=color, width=width, cap="round")


def rice(c, x, y, s, ears=True, width=1.5):
    """A rice plant of the height s with its base at (x, y)."""
    for a, long, bow in ((118, 0.72, 45), (106, 0.9, 35), (92, 0.95, 20), (76, 0.9, -35), (62, 0.72, -45)):
        blade(c, x, y, long * s, a, bow, width)
    if ears:
        for side in (-1, 1):
            top = (x + side * 0.12 * s, y + 0.93 * s)
            tip = (x + side * 0.34 * s, y + 0.70 * s)
            c.spline([(x, y + 0.2 * s), top, (x + side * 0.26 * s, y + 0.88 * s), tip], color=LEAF, width=0.7 * width)
            for t in np.linspace(0, 1, 5):
                gx = top[0] + t * (tip[0] - top[0]) + side * 0.045 * s * math.sin(math.pi * t)
                gy = top[1] + t * (tip[1] - top[1]) + 0.07 * s * math.sin(math.pi * t)
                c.polygon(oval(gx, gy, 0.045 * s, 0.026 * s, -60 * side, 12), fill=GRAIN, color="ink", width=0.35)


def mangrove(c, x, y, s, width=2.2, feet=(-0.42, -0.26, -0.11, 0.12, 0.27, 0.43), leaves=True):
    """A mangrove of the height s on arching roots; (x, y) is the mud under its trunk. Return the point where the roots
    leave the trunk."""
    knot = (x, y + 0.34 * s)
    for k, f in enumerate(feet):
        high = 0.30 - 0.05 * (k % 2)
        c.spline([(x, y + (high + 0.06) * s), (x + 0.62 * f * s, y + 0.86 * high * s), (x + f * s, y)], color=BARK,
                 width=width * 0.75, cap="round")
    c.segment((x, y + 0.24 * s), (x, y + 0.66 * s), color=BARK, width=width * 1.5)
    for dx, dy in ((-0.24, 0.74), (0.24, 0.73), (0.02, 0.84)):
        c.segment((x, y + 0.52 * s), (x + dx * s, y + dy * s), color=BARK, width=width * 0.7)
    for dx, dy, a, b, seed in ((-0.24, 0.76, 0.21, 0.13, 1), (0.25, 0.75, 0.21, 0.13, 2), (0.0, 0.87, 0.25, 0.13, 3)):
        crown = sh.blob(a * s, b * s, rough=0.10, rs=np.random.RandomState(seed), n=60, modes=(5, 11)) + np.array(
            [x + dx * s, y + dy * s])
        c.polygon(crown, fill=PALE_LEAF, color=None)
    if leaves:
        rs = np.random.RandomState(8)
        for dx, dy, a, b in ((-0.24, 0.76, 0.19, 0.11), (0.25, 0.75, 0.19, 0.11), (0.0, 0.87, 0.22, 0.11)):
            for _ in range(13):
                t, r = rs.uniform(0, 2 * math.pi), math.sqrt(rs.uniform(0, 1))
                leaf(c, x + (dx + a * r * math.cos(t)) * s, y + (dy + b * r * math.sin(t)) * s, 0.075 * s, 0.032 * s,
                     rs.uniform(20, 160), width=0.25)
    return knot


def flower(c, x, y, r, fill="accent", turn=90, width=0.5):
    """A flower with five petals."""
    for k in range(5):
        p = polar(x, y, 0.55 * r, turn + 72 * k)
        c.polygon(oval(p[0], p[1], 0.5 * r, 0.32 * r, turn + 72 * k, 16), fill=fill, color="ink", width=width)
    c.circle((x, y), 0.2 * r, fill="white", color="ink", width=width)


def herb(c, x, y, s, flowers=1, width=1.2, fill="accent"):
    """A herb of the height s with pairs of leaves; with no flower it is a small green plant."""
    c.segment((x, y), (x, y + 0.82 * s), color=LEAF, width=width)
    for h in (0.14, 0.36, 0.58):
        for a in (28, 152):
            leaf(c, x, y + h * s, 0.27 * s, 0.11 * s, a, width=0.35)
    if flowers > 1:
        for side in (-1, 1):
            c.segment((x, y + 0.6 * s), (x + side * 0.22 * s, y + 0.80 * s), color=LEAF, width=0.8 * width)
            flower(c, x + side * 0.24 * s, y + 0.84 * s, 0.13 * s, fill)
    if flowers:
        flower(c, x, y + 0.92 * s, 0.15 * s, fill)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words. xgap is how far (points) the name of the x
    axis is under the axis; the name of the y axis starts at the axis and stands above its end."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels,
                             grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")


def hill(x0, x1, y0, high, n=60):
    """A curve like a hill from x0 to x1 that stands on y0."""
    t = np.linspace(-1, 1, n)
    return [(x0 + (u + 1) / 2 * (x1 - x0), y0 + high * math.cos(math.pi * u / 2) ** 2) for u in t]
