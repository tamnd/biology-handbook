"""Helpers shared by the figures of A1, Chapter 8, "Segmented worms and lamp shells". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)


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


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def curve(pts, n=160):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def worm(c, pts, wide, rings, fill=PALE, edge="ink", width=0.8, groove="ink", gw=0.45, belt=None, saddle="white", ends=(0.05, 0.08), n=240):
    """A ringed worm along the line pts, from the rear to the front. belt=(a, b) is the pale thick belt as parts of the length."""
    p = curve(pts, n)
    t = np.linspace(0, 1, n)
    v = wide * np.clip(np.minimum(t / ends[0], (1 - t) / ends[1]), 0.02, 1) ** 0.5
    if belt:
        v[(t > belt[0]) & (t < belt[1])] *= 1.2
    c.polygon(sh.tube(p, v), fill=fill, color=edge, width=width)
    nr = sh.normals(p)
    for u in np.linspace(0, 1, rings + 1)[1:-1]:
        k = int(round(u * (n - 1)))
        if belt and belt[0] < u < belt[1]:
            continue
        c.path([p[k] + nr[k] * v[k] / 2, p[k] - nr[k] * v[k] / 2], color=groove, width=gw)
    if belt:
        a, b = (int(q * (n - 1)) + 1 for q in belt)
        c.polygon(sh.tube(p[a:b], v[a:b]), fill=saddle, color=edge, width=width * 0.8)
    return p, v


# ------------------------------------------------------------------------------------------------ small animals
def earthworm(c, x, y, s, color=GREY):
    q = put(x, y, s)
    worm(c, q([(-0.5, 0.0), (-0.25, 0.055), (0.0, 0.0), (0.25, -0.055), (0.5, 0.0)]), 0.10 * s, 20, fill=color, edge=color, width=0.3, groove="white", gw=0.5, belt=(0.66, 0.78))


def leech(c, x, y, s, color=GREY):
    q = put(x, y, s)
    p = curve(q([(-0.42, -0.06), (-0.2, 0.05), (0.1, 0.05), (0.42, -0.04)]), 60)
    t = np.linspace(0, 1, 60)
    c.polygon(sh.tube(p, s * (0.07 + 0.13 * np.sin(math.pi * (0.95 - 0.8 * t)) ** 1.0)), fill=color, color=color, width=0.3)
    c.polygon(oval(*q([(-0.44, -0.08)])[0], 0.085 * s, 0.05 * s), fill="white", color=color, width=1.2)
    c.polygon(oval(*q([(0.45, -0.06)])[0], 0.05 * s, 0.035 * s), fill="white", color=color, width=1.0)


def ragworm(c, x, y, s, color=GREY, rings=16, angle=0.0):
    q = put(x, y, s, angle=angle)
    p = curve(q([(-0.5, 0.0), (-0.2, 0.05), (0.1, -0.03), (0.40, 0.02)]), 120)
    nr = sh.normals(p)
    t = np.linspace(0, 1, 120)
    v = 0.075 * s * np.clip(np.minimum(t / 0.25, 1), 0.15, 1) ** 0.5
    for u in np.linspace(0.04, 0.96, rings):
        k = int(u * 119)
        for m in (1, -1):
            c.path([p[k], p[k] + m * nr[k] * v[k] * 1.25], color=color, width=1.0)
    c.polygon(sh.tube(p, v), fill=color, color=color, width=0.3)
    e = p[-1]
    d = (p[-1] - p[-6]) / np.hypot(*(p[-1] - p[-6]))
    o = np.array([-d[1], d[0]])
    c.circle(e + d * 0.03 * s, 0.05 * s, fill=color, color=None)
    for m in (1, -1):
        for a, b in ((0.10, 0.04), (0.07, 0.09)):
            c.path([e + d * 0.05 * s, e + d * a * s + m * o * b * s], color=color, width=0.8)


def scaleworm(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.polygon(sh.place(sh.blob(0.44, 0.15, 0, n=40, power=2.4), (x, y), 0, s), fill=color, color=color, width=0.3)
    for k in range(7):
        u = -0.33 + 0.11 * k
        for m in (1, -1):
            c.spline(q([(u, 0.0), (u + 0.05, m * 0.06), (u + 0.01, m * 0.145)]), color="white", width=0.6)
    for m in (1, -1):
        c.path(q([(0.42, m * 0.02), (0.56, m * 0.09)]), color=color, width=0.8)


def fan(c, x, y, r, n=9, lo=25, hi=155, color=GREY, width=1.0, lift=0.0):
    """A fan of feathers or tentacles that opens upward from (x, y)."""
    for a in np.radians(np.linspace(lo, hi, n)):
        e = np.array([x + r * math.cos(a), y + r * math.sin(a)])
        m = np.array([x + 0.45 * r * math.cos(a) * 0.75, y + 0.55 * r * math.sin(a) + lift])
        c.spline([(x, y), m, e], color=color, width=width, cap="round")


def crowned(c, x, y, s, color=GREY, tube=True):
    """A worm in an upright tube with a crown, about s high."""
    if tube:
        c.rounded_rect(x - 0.09 * s, y - 0.5 * s, x + 0.09 * s, y + 0.05 * s, 0.03 * s, fill="white", color=color, width=1.0)
    c.path([(x, y - 0.42 * s), (x, y + 0.08 * s)], color=color, width=0.09 * s * 60)
    fan(c, x, y + 0.08 * s, 0.42 * s, color=color, n=9)


def plumed(c, x, y, s, color=GREY):
    c.rounded_rect(x - 0.10 * s, y - 0.5 * s, x + 0.10 * s, y + 0.10 * s, 0.03 * s, fill="white", color=color, width=1.0)
    c.polygon(oval(x, y + 0.30 * s, 0.10 * s, 0.20 * s), fill=color, color=None)


# ------------------------------------------------------------------------------------------------ shells
def lamp_above(s=1.0):
    """The outline of a lamp shell from above, with the hole at the left end, 1 long, and one half of it."""
    half = [(-0.50, 0.0), (-0.44, 0.09), (-0.28, 0.22), (-0.02, 0.37), (0.22, 0.38), (0.40, 0.26), (0.49, 0.10), (0.50, 0.0)]
    p = sh.spline(half, 8)
    return np.vstack([p, (p * [1, -1])[::-1][1:-1]]) * s


def clam_side(s=1.0):
    """One valve of a clam from the side: lopsided, with a bent beak near the left of the top."""
    return sh.spline([(-0.50, -0.06), (-0.44, 0.10), (-0.32, 0.25), (-0.20, 0.33), (-0.13, 0.36), (-0.10, 0.31), (0.05, 0.27), (0.28, 0.17), (0.45, 0.02), (0.50, -0.12),
                      (0.40, -0.27), (0.12, -0.36), (-0.18, -0.35), (-0.40, -0.24)], 8, closed=True) * s


def valve_side(flip=1, high=0.2, s=1.0):
    """A valve of a lamp shell from the side: flat edge at y = 0, bowed to one side."""
    p = sh.spline([(-0.46, 0.0), (-0.36, 0.55 * high), (-0.10, 0.98 * high), (0.14, 0.95 * high), (0.36, 0.55 * high), (0.50, 0.0)], 8)
    return p * [1, flip] * s
