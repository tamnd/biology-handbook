"""Helpers shared by the figures of F12, Chapter 3, "Safe to eat?". One unit of a drawing is one inch on the page.

The accent marks the microbes in every figure, and nothing else. Food, tools and hands are grey, and leaves are green.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F12"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
SOFT = tint("ink", 0.80)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.92)
CLEAR = tint("muted", 0.96)
GREEN = tint("plastid", 0.45)
LEAF = tint("plastid", 0.65)
WATER = tint("muted", 0.70)
SKIN = tint("ink", 0.90)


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
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + (b or a) * np.sin(t)], axis=1)


def box(x, y, a, b, r):
    """A box with the half sides a and b and round corners of the radius r."""
    t = np.linspace(0, np.pi / 2, 9)
    parts = [np.stack([x + sx * (a - r) + r * np.cos(t + s), y + sy * (b - r) + r * np.sin(t + s)], axis=1)
             for sx, sy, s in ((1, 1, 0), (-1, 1, np.pi / 2), (-1, -1, np.pi), (1, -1, 1.5 * np.pi))]
    return np.vstack(parts)


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


# ------------------------------------------------------------------------------------------------ microbes
def dot(c, x, y, r=0.03, color="accent"):
    c.polygon(oval(x, y, r, n=18), fill=color, color="white", width=0.3)


def rod(c, x, y, long, angle, wide=0.0, color="accent"):
    a = np.radians(angle)
    d = np.array([np.cos(a), np.sin(a)]) * long / 2
    p = np.linspace(np.array([x, y]) - d, np.array([x, y]) + d, 6)
    c.polygon(sh.tube(p, wide or long * 0.36), fill=color, color=None)


def scatter(n, r, seed=3, gap=None):
    """n places in a circle of the radius r, spread out evenly but not in rows."""
    rng = np.random.default_rng(seed)
    pts = [rng.uniform(-0.5, 0.5, 2) * r]
    while len(pts) < n:
        cand = rng.uniform(-r, r, (60, 2))
        cand = cand[np.hypot(*cand.T) < r]
        d = np.min(np.hypot(*(cand[:, None, :] - np.array(pts)[None]).transpose(2, 0, 1)), axis=1)
        pts.append(cand[np.argmax(d)])
    return np.array(pts)


def view(c, x, y, r, fill=CLEAR):
    """The round field of an enlarged view."""
    c.polygon(oval(x, y, r, n=90), fill=fill, color="ink", width=1.0)


# ------------------------------------------------------------------------------------------------ the kitchen
def pot(c, x, y, wide, high, lid=True, steam=False, k=1.0):
    """A cooking pot that stands on y. high is the height without the lid."""
    a = wide / 2
    for m in (1, -1):
        line(c, (x + m * a, y + 0.78 * high), (x + m * (a + 0.13 * wide), y + 0.74 * high), (x + m * (a + 0.13 * wide), y + 0.56 * high), (x + m * a, y + 0.52 * high), width=2.0 * k)
    c.polygon([(x - a, y + high), (x - a, y + 0.10 * high), (x - 0.86 * a, y), (x + 0.86 * a, y), (x + a, y + 0.10 * high), (x + a, y + high)], fill=PALE, color="ink", width=1.3 * k)
    if lid:
        t = np.linspace(0, np.pi, 30)
        c.polygon(np.stack([x + 1.05 * a * np.cos(t), y + high + 0.20 * wide * np.sin(t)], axis=1), fill=SOFT, color="ink", width=1.2 * k)
        c.polygon(oval(x, y + high + 0.24 * wide, 0.07 * wide, 0.05 * wide), fill=DARK, color=None)
    else:
        c.path([(x - 1.05 * a, y + high), (x + 1.05 * a, y + high)], color="ink", width=1.8 * k)
    if steam:
        top = y + high + (0.32 * wide if lid else 0.08 * wide)
        waves(c, x, top, 0.5 * wide, 0.42 * wide, 3, k)


def waves(c, x, y, wide, high, n=3, k=1.0, color=GREY):
    """n wavy lines that rise from y."""
    for i in range(n):
        u = x + (i - (n - 1) / 2) * wide / max(n - 1, 1)
        t = np.linspace(0, 1, 9)
        line(c, *np.stack([u + 0.08 * wide * np.sin(2 * np.pi * t * 1.25), y + high * t], axis=1), color=color, width=1.2 * k)


def fridge(c, x, y, wide, high, k=1.0, shelves=3, boxes=True):
    """A refrigerator without its door, that stands on y. x is its middle."""
    a = wide / 2
    c.polygon(box(x, y + high / 2, a, high / 2, 0.08 * wide), fill=SOFT, color="ink", width=1.3 * k)
    m = 0.09 * wide
    rect(c, x - a + m, y + m, x + a - m, y + high - m, fill="white", color="ink", width=0.8 * k)
    step = (high - 2 * m) / shelves
    for i in range(shelves):
        v = y + m + step * i
        if i:
            c.path([(x - a + m, v), (x + a - m, v)], color="ink", width=1.0 * k)
        if boxes:
            for u, s, h, f in ((-0.20, 0.30, 0.42, PALE), (0.19, 0.24, 0.62 if i % 2 else 0.30, FAINT)):
                rect(c, x + (u - s / 2) * wide, v + 0.01, x + (u + s / 2) * wide, v + 0.01 + h * step, fill=f, color="ink", width=0.7 * k)


def tap(c, x, y, s, k=1.0, water=0.0):
    """A tap whose mouth is at (x, y) and whose pipe comes from the right. water is the length of the stream."""
    if water:
        c.polygon([(x - 0.055 * s, y), (x + 0.055 * s, y), (x + 0.075 * s, y - water), (x - 0.075 * s, y - water)], fill=WATER, color=None)
        for u in (-0.03, 0.03):
            line(c, (x + u * s, y - 0.02), (x + u * 1.3 * s, y - 0.5 * water), (x + u * s, y - water + 0.02), color="white", width=0.8 * k)
    c.polygon(sh.tube(sh.spline([(x + 0.80 * s, y + 0.30 * s), (x + 0.35 * s, y + 0.34 * s), (x + 0.06 * s, y + 0.26 * s), (x, y)], 10), 0.17 * s), fill=MID, color="ink", width=1.0 * k)
    c.path([(x + 0.46 * s, y + 0.42 * s), (x + 0.46 * s, y + 0.60 * s)], color="ink", width=2.4 * k)
    c.path([(x + 0.28 * s, y + 0.61 * s), (x + 0.64 * s, y + 0.61 * s)], color="ink", width=3.0 * k)


FINGERS = [(-0.205, 0.10, 10, 0.40, 0.105), (-0.07, 0.15, 3, 0.47, 0.11), (0.07, 0.14, -4, 0.43, 0.105), (0.20, 0.07, -13, 0.33, 0.092)]


def hand_line():
    """The outline of an open right hand with the palm to the front, about 1.1 high, with the wrist at the bottom."""
    out = [np.array([(-0.17, -0.52), (-0.18, -0.36), (-0.25, -0.24)])]
    out.append(sh.spline([(-0.25, -0.24), (-0.38, -0.08), (-0.475, 0.07), (-0.50, 0.15), (-0.45, 0.185), (-0.39, 0.12), (-0.30, 0.0), (-0.265, -0.01)], 6))
    for bx, by, ang, long, wide in FINGERS:
        a = np.radians(90 + ang)
        d, s = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])
        b, r = np.array([bx, by]), wide / 2
        t = np.linspace(0, np.pi, 12)
        tip = b + d * (long - r)
        arc = tip + r * 0.92 * (np.cos(t)[:, None] * s + np.sin(t)[:, None] * d)
        out.append(np.vstack([b + s * r - d * 0.02, arc, b - s * r - d * 0.02]))
    out.append(sh.spline([(0.262, 0.03), (0.285, -0.08), (0.255, -0.24), (0.185, -0.37), (0.17, -0.52)], 6))
    return np.vstack(out)


HAND = hand_line()


def hand(c, q, k=1.0, fill=SKIN, lines=True):
    c.polygon(q(HAND), fill=fill, color=None)
    c.path(q(HAND), color="ink", width=1.2 * k)
    if lines:
        line(c, *q([(-0.21, 0.02), (-0.08, -0.05), (-0.03, -0.22), (-0.06, -0.33)]), color=GREY, width=0.8 * k)
        line(c, *q([(-0.20, 0.05), (-0.03, 0.03), (0.13, -0.05)]), color=GREY, width=0.8 * k)
        line(c, *q([(0.23, 0.01), (0.08, 0.02), (-0.03, 0.085)]), color=GREY, width=0.8 * k)


def washing(c, x, y, s, k=1.0, foam=True):
    """Two hands that rub each other, seen from the side, about 1.3 s wide, with the middle at (x, y)."""
    for m, dy in ((-1, 0.0), (1, 0.05)):
        q = put(x, y + dy * s, s, 0, m > 0)
        p = closed((-0.70, 0.02), (-0.40, 0.13), (-0.12, 0.17), (0.14, 0.12), (0.27, 0.03), (0.24, -0.06), (0.05, -0.10), (-0.20, -0.13), (-0.42, -0.13), (-0.70, -0.17))
        c.polygon(q(p), fill=SKIN, color="ink", width=1.1 * k)
        for i in range(3):
            line(c, *q([(-0.02 + 0.015 * i, 0.105 - 0.062 * i), (0.10, 0.085 - 0.055 * i), (0.22, 0.045 - 0.045 * i)]), width=0.7 * k)
        rect(c, x + m * 0.72 * s - 0.05 * s, y + (dy - 0.20) * s, x + m * 0.72 * s + 0.05 * s, y + (dy + 0.06) * s, fill=MID, color="ink", width=0.9 * k)
    if foam:
        for u, v, r in ((-0.17, 0.17, 0.05), (-0.07, 0.205, 0.062), (0.05, 0.21, 0.052), (0.15, 0.18, 0.045), (-0.02, 0.27, 0.04), (0.25, 0.13, 0.03), (-0.26, 0.13, 0.03)):
            c.circle((x + u * s, y + v * s), r * s, fill="white", color="ink", width=0.7 * k)


def chicken(c, q, k=1.0, fill=PALE):
    """A raw chicken on its back, 1 long, with its foot line at y = 0."""
    c.polygon(q(closed((-0.48, 0.16), (-0.34, 0.40), (-0.06, 0.48), (0.22, 0.38), (0.34, 0.20), (0.24, 0.03), (-0.10, 0.0), (-0.38, 0.02))), fill=fill, color="ink", width=1.2 * k)
    c.polygon(q(closed((0.02, 0.10), (0.14, 0.30), (0.30, 0.36), (0.44, 0.33), (0.485, 0.27), (0.42, 0.22), (0.28, 0.12), (0.14, 0.04))), fill=fill, color="ink", width=1.1 * k)
    c.polygon(q(closed((0.45, 0.33), (0.51, 0.375), (0.56, 0.35), (0.535, 0.31), (0.56, 0.27), (0.51, 0.245), (0.47, 0.27))), fill="white", color="ink", width=0.9 * k)
    line(c, *q([(-0.32, 0.26), (-0.20, 0.16), (-0.06, 0.18), (-0.18, 0.27), (-0.26, 0.33)]), width=0.9 * k)


def board(c, x, y, wide, k=1.0, fill=SOFT):
    """A cutting board from the side; its upper side is at y."""
    c.polygon(box(x, y - 0.035, wide / 2, 0.035, 0.025), fill=fill, color="ink", width=1.1 * k)


def lettuce(c, q, k=1.0):
    """A heap of leaves, 1 wide, with its foot line at y = 0."""
    for u, v, s, a, f in ((-0.24, 0.20, 0.50, 30, GREEN), (0.24, 0.20, 0.50, -30, GREEN), (0.0, 0.26, 0.56, 0, LEAF), (-0.14, 0.12, 0.46, 60, LEAF), (0.16, 0.12, 0.46, -62, LEAF)):
        t = np.linspace(0, 2 * np.pi, 72)
        r = 1 + 0.07 * np.sin(9 * t)
        leaf = np.stack([0.34 * r * np.cos(t), 0.46 * r * np.sin(t)], axis=1)
        p = sh.place(leaf, (u, v), a, s, False)
        c.polygon(q(p), fill=f, color="ink", width=0.8 * k)
        line(c, *q(sh.place(np.array([(0, -0.40), (0.02, 0.0), (0, 0.32)]), (u, v), a, s, False)), color="white", width=1.0 * k)


def bowl(c, x, y, wide, deep, k=1.0, fill="white"):
    """A bowl with its rim at y."""
    t = np.linspace(np.pi, 2 * np.pi, 40)
    p = np.stack([x + wide / 2 * np.cos(t), y + deep * np.sin(t)], axis=1)
    c.polygon(p, fill=fill, color="ink", width=1.3 * k)
    c.path([(x - 0.18 * wide, y - deep), (x + 0.18 * wide, y - deep)], color="ink", width=2.4 * k)


def knife(c, q, k=1.0):
    """A knife, 1 long, with its point at the left and the edge below."""
    c.polygon(q([(-0.50, 0.04)] + list(sh.spline([(-0.50, 0.04), (-0.44, -0.03), (-0.30, -0.065), (0.12, -0.065)], 8)) + [(0.12, 0.045)]), fill=FAINT, color="ink", width=0.9 * k)
    c.polygon(q(box(0.31, -0.005, 0.20, 0.055, 0.04)), fill=DARK, color="ink", width=0.8 * k)


def thermo(c, x, y, high, level, k=1.0):
    """A small thermometer with its bulb at y. level is the share of the tube that is filled."""
    r = 0.075 * high
    c.polygon(box(x, y + high / 2 + r, 0.62 * r, high / 2, 0.6 * r), fill="white", color="ink", width=1.0 * k)
    c.circle((x, y + r), 1.15 * r, fill=DARK, color="ink", width=1.0 * k)
    c.path([(x, y + r), (x, y + 2 * r + level * 0.85 * high)], color=DARK, width=2.6 * k)


def clock(c, x, y, r, hour, minute=0, k=1.0):
    c.circle((x, y), r, fill="white", color="ink", width=1.6 * k)
    for i in range(12):
        a = i * np.pi / 6
        c.path([(x + 0.80 * r * np.sin(a), y + 0.80 * r * np.cos(a)), (x + 0.92 * r * np.sin(a), y + 0.92 * r * np.cos(a))], color="ink", width=0.8 * k)
    for a, s, t in ((minute * np.pi / 30, 0.70, 1.3), ((hour + minute / 60) * np.pi / 6, 0.46, 2.1)):
        c.path([(x, y), (x + s * r * np.sin(a), y + s * r * np.cos(a))], color="ink", width=t * k)


def nose(c, q, k=1.0):
    """The lower half of a face from the side, looking left: brow, nose and lips, 1 high."""
    p = [(0.10, 0.50), (0.06, 0.36), (0.02, 0.22), (-0.12, 0.02), (-0.22, -0.09), (-0.20, -0.17), (-0.08, -0.19), (0.0, -0.20), (0.0, -0.28), (-0.06, -0.34), (-0.03, -0.40), (0.0, -0.42), (-0.03, -0.47), (0.02, -0.53)]
    out = np.vstack([sh.spline(p, 6), sh.spline([(0.36, -0.53), (0.50, -0.25), (0.54, 0.05), (0.48, 0.33), (0.36, 0.50)], 8)])
    c.polygon(q(out), fill=SKIN, color=None)
    line(c, *q(p), width=1.4 * k)
    line(c, *q([(-0.02, -0.10), (-0.05, -0.05), (-0.01, 0.0), (0.05, -0.04)]), width=1.0 * k)
    c.polygon(q(oval(-0.105, -0.155, 0.035, 0.018)), fill=DARK, color=None)
    line(c, *q([(0.16, 0.30), (0.27, 0.26), (0.38, 0.31)]), width=1.3 * k)
