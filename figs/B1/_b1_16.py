"""Helpers shared by the figures of B1, Chapter 16, "Microbes at work". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
CHEESE = tint("muted", 0.72)
WATER = tint("muted", 0.86)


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


def oval(x, y, a, b=0.0, angle=0.0, n=72):
    t = np.radians(angle)
    p = sh.blob(a, b or a, rough=0, n=n)
    return p @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]) + np.array([x, y])


def rod(c, x, y, long, wide, angle=0.0, fill=PALE, color="ink", width=0.7):
    """A rod shaped cell: a capsule of the full length `long`."""
    r, h = wide / 2, long / 2 - wide / 2
    a = np.radians(np.linspace(-90, 90, 9 if wide < 0.2 else 40))
    right = np.stack([h + r * np.cos(a), r * np.sin(a)], axis=1)
    p = np.vstack([right, -right])
    t = math.radians(angle)
    q = p @ np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]]) + np.array([x, y])
    c.polygon(q, fill=fill, color=color, width=width)


def ball(c, x, y, r, fill=PALE, color="ink", width=0.7):
    c.polygon(oval(x, y, r, n=24), fill=fill, color=color, width=width)


def chain(c, x, y, r, n, angle=0.0, fill=PALE, bend=0.0, **kw):
    """Balls in a chain, as in Streptococcus."""
    t = math.radians(angle)
    for k in range(n):
        u = (k - (n - 1) / 2) * 1.85 * r
        v = bend * math.sin(k * 0.9)
        ball(c, x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t), r, fill, **kw)


def yeast(c, x, y, s, angle=0.0, bud=False, fill=PALE, color="ink", width=0.7):
    """An oval yeast cell of the length s, with a bud if asked."""
    if bud:
        t = math.radians(angle + 35)
        c.polygon(oval(x + 0.62 * s * math.cos(t), y + 0.62 * s * math.sin(t), 0.22 * s, 0.18 * s, angle + 35, 24), fill=fill, color=color, width=width)
    c.polygon(oval(x, y, 0.5 * s, 0.38 * s, angle, 32), fill=fill, color=color, width=width)


def bell(c, x, y, s, angle=90.0, stalk=1.0, fill="white", width=0.8):
    """A stalked ciliate: a bell of the length s on a stalk that starts at (x, y) and leans to `angle`."""
    t = math.radians(angle - 90)
    m = np.array([[math.cos(t), math.sin(t)], [-math.sin(t), math.cos(t)]])
    q = lambda p: np.array(p, dtype=float) @ m * s + np.array([x, y])
    c.spline(q([(0, 0), (0.05, 0.35 * stalk), (-0.04, 0.7 * stalk), (0, stalk)]), color="ink", width=width)
    b = np.array([(0.0, 0.0), (0.20, 0.10), (0.32, 0.38), (0.33, 0.68), (0.44, 0.90), (0.36, 0.98), (0, 1.02), (-0.36, 0.98), (-0.44, 0.90), (-0.33, 0.68), (-0.32, 0.38), (-0.20, 0.10)]) + [0, stalk]
    for u in np.linspace(-0.40, 0.40, 8):
        c.path(q([(u, stalk + 0.98), (u * 1.35, stalk + 1.26 - 0.3 * abs(u))]), color="ink", width=0.6)
    c.polygon(sh.spline(q(b), 6, closed=True), fill=fill, color="ink", width=width)
    n = q([(-0.14, stalk + 0.62), (-0.10, stalk + 0.44), (0.06, stalk + 0.38), (0.16, stalk + 0.48)])
    c.spline(n, color=GREY, width=2.2, cap="round")


def flake(c, x, y, s, name="flake", n=90, cells=1.0):
    """A flake of sludge: a loose heap of rods, balls and threads round (x, y), about s wide."""
    rs = sh.rng("b1-16", name)
    c.polygon(sh.blob(0.50 * s, 0.36 * s, 0.13, rs=rs, n=40) + np.array([x, y]), fill=FAINT, color=GREY, width=0.6)
    for k in range(3):
        a = rs.uniform(0, 2 * math.pi)
        p0 = np.array([x + 0.1 * s * math.cos(a), y + 0.08 * s * math.sin(a)])
        p1 = np.array([x + 0.60 * s * math.cos(a), y + 0.44 * s * math.sin(a)])
        o = np.array([-(p1 - p0)[1], (p1 - p0)[0]]) * 0.18
        c.spline([p0, (p0 + p1) / 2 + o, p1], color=GREY, width=0.9)
    for k in range(n):
        a, r = rs.uniform(0, 2 * math.pi), math.sqrt(rs.uniform(0, 1))
        px, py = x + 0.43 * s * r * math.cos(a), y + 0.29 * s * r * math.sin(a)
        g = tint("ink", float(rs.uniform(0.45, 0.80)))
        if k % 3:
            rod(c, px, py, 0.055 * s * cells, 0.020 * s * cells, float(rs.uniform(0, 180)), fill=g, color=None)
        else:
            c.circle((px, py), 0.013 * s * cells, fill=g, color=None)


def tank(c, x0, y0, x1, y1, level=0.8, fill=WATER, edge="ink", width=1.1, lid=True):
    """An upright closed tank with rounded ends and a liquid up to `level`."""
    h = y1 - y0
    c.rounded_rect(x0, y0, x1, y1, min(0.14, (x1 - x0) / 3), fill="white", color=edge, width=width)
    c.rounded_rect(x0 + 0.03, y0 + 0.03, x1 - 0.03, y0 + level * h, min(0.12, (x1 - x0) / 3.2), fill=fill, color=None)


def bubbles(c, x0, x1, y0, y1, n, name, r=0.018, color="ink"):
    rs = sh.rng("b1-16", name)
    for _ in range(n):
        c.circle((rs.uniform(x0, x1), rs.uniform(y0, y1)), r * rs.uniform(0.7, 1.3), fill="white", color=color, width=0.5)


def pot(c, x, y, s, fill="white"):
    """A yoghurt pot: s wide at the top, standing on y."""
    c.polygon([(x - 0.38 * s, y), (x + 0.38 * s, y), (x + 0.48 * s, y + 0.95 * s), (x - 0.48 * s, y + 0.95 * s)], fill=fill, color="ink", width=1.0)
    c.polygon(oval(x, y + 0.95 * s, 0.50 * s, 0.10 * s), fill=PALE, color="ink", width=1.0)


def cheese(c, x, y, s, wedge=True, floor="white"):
    """A flat round cheese with a white rind, s wide, standing on y. A wedge in front is cut out."""
    a, b, h = 0.5 * s, 0.17 * s, 0.30 * s
    t = np.radians(np.linspace(180, 360, 30))
    side = np.vstack([np.stack([x + a * np.cos(t), y + b + b * np.sin(t)], axis=1), np.stack([x + a * np.cos(t[::-1]), y + b + h + b * np.sin(t[::-1])], axis=1)])
    c.polygon(side, fill=FAINT, color="ink", width=1.0)
    c.polygon(oval(x, y + b + h, a, b), fill="white", color="ink", width=1.0)
    if wedge:
        m = np.array([x + 0.02 * s, y + b + h + 0.01 * s])
        p, q = math.radians(248), math.radians(330)
        A = np.array([x + a * math.cos(p), y + b + h + b * math.sin(p)])
        B = np.array([x + a * math.cos(q), y + b + h + b * math.sin(q)])
        d = np.array([0, -h])
        arc = np.array([[x + a * math.cos(v), y + b + h + b * math.sin(v)] for v in np.linspace(p, q, 10)])
        c.polygon(np.vstack([m, arc, (arc + d)[::-1], m + d]), fill=floor, color=floor, width=3.0)
        c.polygon([m, A, A + d, m + d], fill=CHEESE, color="ink", width=0.9)
        c.polygon([m, B, B + d, m + d], fill=tint("muted", 0.62), color="ink", width=0.9)


def loaf(c, x, y, s, fill=tint("ink", 0.55)):
    p = sh.spline([(-0.48, 0.0), (-0.52, 0.16), (-0.44, 0.34), (-0.18, 0.44), (0.15, 0.44), (0.42, 0.34), (0.50, 0.16), (0.47, 0.0)], 8) * s + np.array([x, y])
    c.polygon(p, fill=fill, color="ink", width=1.0)
    for u in (-0.26, -0.02, 0.22):
        c.spline(np.array([(u - 0.06, 0.24), (u, 0.33), (u + 0.09, 0.38)]) * s + np.array([x, y]), color="white", width=1.4)
