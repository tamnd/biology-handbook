"""Helpers shared by the figures of F12, Chapter 16, "Is it true?". One unit of a drawing is one inch on the page.

Most things are drawn in their own small frame; `put` moves, turns, mirrors and scales it.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
SOFT = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
RED = tint("accent", 0.45)

# One colour for each of the seven questions, always together with its number.
PENS = ["dna", "rna", "signal", "plastid", "water", "membrane", "protein"]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s=1.0, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def folk(c, x, y, s, fill="white", k=1.0):
    """A small person from the front, s tall, with the feet at (x, y)."""
    q = put(x, y, s)
    body = closed((0.0, 0.70), (0.15, 0.68), (0.20, 0.56), (0.17, 0.34), (0.13, 0.30), (0.11, 0.02), (0.02, 0.02), (0.0, 0.26), (-0.02, 0.02), (-0.11, 0.02), (-0.13, 0.30), (-0.17, 0.34),
                  (-0.20, 0.56), (-0.15, 0.68), n=5)
    c.polygon(q(body), fill=fill, color="ink", width=0.8 * k)
    c.polygon(q(oval(0, 0.85, 0.125, 0.14, n=24)), fill=fill, color="ink", width=0.8 * k)


def pen(c, x0, y0, x1, y1, color, wide=0.055):
    """A pen from its end (x0, y0) to its tip (x1, y1)."""
    a, b = np.array([x0, y0]), np.array([x1, y1])
    d = (b - a) / np.hypot(*(b - a))
    n = np.array([-d[1], d[0]]) * wide / 2
    neck = b - d * wide * 1.9
    cap = a + d * wide * 2.2
    c.polygon([a + n, neck + n, neck - n, a - n], fill=color, color="ink", width=0.7)
    c.polygon([neck + n, b, neck - n], fill="white", color="ink", width=0.7)
    c.polygon([b - d * wide * 0.7 + n * 0.37, b, b - d * wide * 0.7 - n * 0.37], fill=color, color=None)
    c.segment(cap + n, cap - n, color="ink", width=0.7)


def ginkgo(c, q, k=1.0, fill=SOFT):
    """A leaf of the ginkgo: a fan with a slit, on a long stalk. One unit wide, the root of the fan at (0, 0)."""
    edge = [(0.0, 0.0), (0.16, 0.12), (0.34, 0.24), (0.52, 0.34), (0.50, 0.50), (0.38, 0.62), (0.24, 0.66), (0.13, 0.71), (0.05, 0.66)]
    right = sh.spline(edge, 8)
    left = right[::-1] * np.array([-1, 1])
    slit = np.array([(0.0, 0.42)])
    c.polygon(q(np.vstack([right, slit, left])), fill=fill, color="ink", width=0.8 * k)
    for t in (0.75, 0.42, 0.18, -0.18, -0.42, -0.75):
        a = np.array([0.0, 0.03])
        c.path(q([a + 0.35 * np.array([t * 0.55, 0.50]), a + np.array([t * 0.53, 0.50 - 0.12 * abs(t)])]), color="ink", width=0.4 * k)
    line(c, *q([(0.0, 0.02), (-0.02, -0.20), (0.05, -0.42)]), width=1.1 * k)


def bracelet(c, x, y, s, k=1.0, fill=RED):
    """An open bracelet that lies on a table: a band bent to a ring with a gap at the front."""
    a = np.radians(np.linspace(-62, 242, 70))
    out = np.stack([0.5 * np.cos(a), 0.24 * np.sin(a)], axis=1)
    lift = np.array([0.0, 0.15])
    q = put(x, y, s)
    back = [p for p in out]
    # the inner side at the back, then the outer side at the front left and right
    c.polygon(q(np.vstack([back, (out + lift)[::-1]])), fill=tint("accent", 0.65), color="ink", width=0.9 * k)
    for lo, hi in ((-62, 0), (180, 242)):
        t = np.radians(np.linspace(lo, hi, 24))
        front = np.stack([0.5 * np.cos(t), 0.24 * np.sin(t)], axis=1)
        c.polygon(q(np.vstack([front, (front + lift)[::-1]])), fill=fill, color="ink", width=0.9 * k)


def chocolate(c, P, cols=6, rows=3, k=1.0):
    """A bar of chocolate with a corner broken off. P(u, v) maps the unit square to the page."""
    du, dv = 1 / cols, 1 / rows
    edge = [(0, 0), (1, 0), (1, 1 - 1.15 * dv), (1 - 0.35 * du, 1 - 0.95 * dv), (1 - 0.75 * du, 1 - 1.05 * dv), (1 - 1.1 * du, 1 - 0.62 * dv), (1 - 0.95 * du, 1 - 0.30 * dv), (1 - 1.2 * du, 1), (0, 1)]
    c.polygon([P(*e) for e in edge], fill=DARK, color="ink", width=1.0 * k)
    for i in range(cols):
        for j in range(rows):
            if i == cols - 1 and j == rows - 1:
                continue
            m = 0.16
            c.polygon([P((i + a) * du, (j + b) * dv) for a, b in ((m, m), (1 - m, m), (1 - m, 1 - m), (m, 1 - m))], fill=GREY, color="ink", width=0.5 * k)


def crumb(c, P, k=1.0):
    c.polygon([P(*e) for e in ((0.0, 0.1), (0.7, 0.0), (1.0, 0.55), (0.65, 1.0), (0.1, 0.9))], fill=DARK, color="ink", width=0.8 * k)


def jar(c, x, y, s, k=1.0, leaf=True):
    """A jar of tablets, s tall, with its middle bottom at (x, y)."""
    q = put(x, y, s)
    c.polygon(q([(-0.30, 0.0), (0.30, 0.0), (0.33, 0.04), (0.33, 0.70), (0.24, 0.80), (-0.24, 0.80), (-0.33, 0.70), (-0.33, 0.04)]), fill="white", color="ink", width=1.0 * k)
    c.polygon(q([(-0.27, 0.80), (0.27, 0.80), (0.27, 1.0), (-0.27, 1.0)]), fill=SOFT, color="ink", width=1.0 * k)
    for u in np.linspace(-0.18, 0.18, 4):
        c.path(q([(u, 0.83), (u, 0.97)]), color="ink", width=0.5 * k)
    c.polygon(q([(-0.33, 0.14), (0.33, 0.14), (0.33, 0.62), (-0.33, 0.62)]), fill=FAINT, color="ink", width=0.7 * k)
    if leaf:
        ginkgo(c, put(x, y + 0.305 * s, 0.42 * s), 0.7 * k)


def sheet(c, x, y, wide, tall, lines=8, k=1.0, fill="white", first=0.0, turn=0.0):
    """A sheet with a title and lines of grey print; (x, y) is its lower left corner."""
    q = put(x, y, 1.0, turn)
    c.polygon(q([(0, 0), (wide, 0), (wide, tall), (0, tall)]), fill=fill, color="ink", width=0.9 * k)
    c.path(q([(0.12 * wide, tall * 0.90), (0.80 * wide, tall * 0.90)]), color="ink", width=1.6 * k)
    for i, v in enumerate(np.linspace(0.78 - first, 0.10, lines)):
        c.path(q([(0.12 * wide, tall * v), ((0.88 if i % 4 != 3 else 0.60) * wide, tall * v)]), color="muted", width=0.7 * k)
    return q


def telephone(c, x, y, wide, tall, k=1.0):
    """A telephone with a search field and a list of results; (x, y) is its lower left corner."""
    c.rounded_rect(x, y, x + wide, y + tall, 0.10 * wide, fill=DARK, color="ink", width=1.0 * k)
    a, b = x + 0.07 * wide, x + 0.93 * wide
    c.polygon([(a, y + 0.07 * tall), (b, y + 0.07 * tall), (b, y + 0.93 * tall), (a, y + 0.93 * tall)], fill="white", color="ink", width=0.6 * k)
    c.rounded_rect(a + 0.07 * wide, y + 0.78 * tall, b - 0.07 * wide, y + 0.88 * tall, 0.04 * tall, fill="white", color="accent", width=1.2 * k)
    m = (b - 0.17 * wide, y + 0.838 * tall)
    c.circle(m, 0.020 * tall, color="ink", width=0.8 * k)
    c.segment((m[0] + 0.015 * tall, m[1] - 0.015 * tall), (m[0] + 0.032 * tall, m[1] - 0.032 * tall), color="ink", width=1.0 * k)
    for i in range(4):
        v = y + (0.68 - 0.155 * i) * tall
        c.segment((a + 0.08 * wide, v), (b - 0.10 * wide, v), color="ink", width=1.2 * k)
        c.segment((a + 0.08 * wide, v - 0.05 * tall), (b - 0.28 * wide, v - 0.05 * tall), color="muted", width=0.7 * k)


def balance(c, x, y, s, tilt=0.0, k=1.0):
    """A pair of scales, s tall, with its foot at (x, y); tilt lowers the left pan."""
    q = put(x, y, s)
    c.polygon(q([(-0.24, 0.0), (0.24, 0.0), (0.16, 0.06), (-0.16, 0.06)]), fill=GREY, color="ink", width=0.8 * k)
    c.path(q([(0, 0.06), (0, 0.90)]), color="ink", width=1.8 * k)
    a, b = np.array((-0.52, 0.86 - tilt)), np.array((0.52, 0.86 + tilt))
    c.path(q([a, b]), color="ink", width=1.6 * k)
    c.polygon(q(oval(0, 0.88, 0.04, n=20)), fill="ink", color=None)
    pans = []
    for p in (a, b):
        c.path(q([p + (-0.22, -0.44), p, p + (0.22, -0.44)]), color="ink", width=0.7 * k)
        t = np.radians(np.linspace(180, 360, 24))
        c.polygon(q(p + np.array([0, -0.44]) + np.stack([0.25 * np.cos(t), 0.12 * np.sin(t)], axis=1)), fill="white", color="ink", width=0.9 * k)
        pans.append(q([p + np.array([0, -0.44])])[0])
    return pans


def coin(c, x, y, r, k=1.0):
    c.circle((x, y - 0.12 * r), r, fill=GREY, color="ink", width=0.9 * k)
    c.circle((x, y), r, fill="white", color="ink", width=0.9 * k)
    c.circle((x, y), 0.78 * r, color="ink", width=0.6 * k)


def clock(c, x, y, r, hour, minute=0.0, k=1.0):
    c.circle((x, y), r, fill="white", color="ink", width=1.4 * k)
    for i in range(12):
        a = np.radians(30 * i)
        d = np.array([np.sin(a), np.cos(a)])
        c.path([(x, y) + d * r * (0.76 if i % 3 == 0 else 0.84), (x, y) + d * r * 0.93], color="ink", width=0.8 * k)
    a, b = np.radians(30 * (hour + minute / 60)), np.radians(6 * minute)
    c.path([(x, y), (x + 0.48 * r * np.sin(a), y + 0.48 * r * np.cos(a))], color="ink", width=2.0 * k)
    c.path([(x, y), (x + 0.72 * r * np.sin(b), y + 0.72 * r * np.cos(b))], color="ink", width=1.2 * k)
    c.circle((x, y), 0.06 * r, fill="ink", color=None)


def cup(c, x, y, s=1.0):
    """A cup with its middle bottom at (x, y)."""
    q = put(x, y, s)
    line(c, *q([(0.10, 0.13), (0.17, 0.12), (0.16, 0.05), (0.08, 0.04)]), width=1.2)
    c.polygon(q([(-0.11, 0.16), (-0.085, 0.0), (0.085, 0.0), (0.11, 0.16)]), fill="white", color="ink", width=1.0)
    c.polygon(q(oval(0, 0.16, 0.11, 0.022, n=24)), fill=DARK, color="ink", width=0.8)


def field(x0, y0, cols, rows, step):
    """The points of a grid from the top left, row by row; (x0, y0) is the lower left corner of the field."""
    return np.array([(x0 + (i + 0.5) * step, y0 + (rows - j - 0.5) * step) for j in range(rows) for i in range(cols)])
