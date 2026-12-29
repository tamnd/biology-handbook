"""Helpers shared by the figures of P1, Chapter 10, "Flowers bring pollen to egg". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
LEAF = tint("plastid", 0.45)
YOUNG = tint("plastid", 0.72)
ONE = tint("series3", 0.5)       # one set of chromosomes, with the letter n
ONE_PALE = tint("series3", 0.82)
TWO = tint("series4", 0.5)       # two sets, with 2n
TWO_PALE = tint("series4", 0.82)
THREE = tint("series2", 0.60)    # three sets, with 3n
PETAL = "#F5CF5C"               # a real yellow, for the petals of the pumpkin and the grains of yellow maize
CREAM = tint("series2", 0.84)
DUST = tint("series2", 0.15)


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


def put(x, y, s=1.0, flip=False, angle=0.0):
    """A function that places the points of a drawing at (x, y)."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def curve(pts, n=160):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(pts, 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def loop(pts, n=10):
    return sh.spline(pts, n, closed=True)


def band(c, pts, wide, fill, edge="ink", width=0.8, n=120):
    """A tube of one width along a smooth line, with an outline and open ends."""
    p = curve(pts, n)
    c.polygon(sh.tube(p, wide), fill=fill, color=edge, width=width)
    return p


def cross(c, x, y, r=0.10, width=2.4):
    c.path([(x - r, y - r), (x + r, y + r)], color="white", width=width + 2.2)
    c.path([(x - r, y + r), (x + r, y - r)], color="white", width=width + 2.2)
    c.path([(x - r, y - r), (x + r, y + r)], color="ink", width=width)
    c.path([(x - r, y + r), (x + r, y - r)], color="ink", width=width)


def nucleus(c, x, y, letter="n", r=0.085, edge="series3", wide=1.0):
    """A nucleus with the number of its chromosome sets."""
    c.polygon(oval(x, y, r * wide, r), fill="white", color=edge, width=1.0)
    if letter:
        c.label((x, y), letter, pos="center")


def grain(c, x, y, r=0.05, fill=DUST, edge="ink", width=0.5):
    c.circle((x, y), r, fill=fill, color=edge, width=width)


def tip_of(line_pts, wide, fill, c, edge="ink", width=0.8):
    """A pollen tube with a round tip at the end of the line."""
    p = curve(line_pts, 120)
    d = (p[-1] - p[-4]) / np.hypot(*(p[-1] - p[-4]))
    o = np.array([-d[1], d[0]]) * wide / 2
    n = sh.normals(p) * wide / 2
    a = math.atan2(o[1], o[0])
    cap = [p[-1] + wide / 2 * np.array([math.cos(a - t), math.sin(a - t)]) for t in np.linspace(0, math.pi, 14)]
    if np.dot(n[-1], o) < 0:
        n = -n
    c.polygon(np.vstack([p + n, cap, (p - n)[::-1]]), fill=fill, color=edge, width=width)
    return p


def sperm(c, x, y, angle=0.0, s=1.0, letter=""):
    c.polygon(oval(x, y, 0.075 * s, 0.042 * s, angle), fill="series3", color="ink", width=0.5)


# ------------------------------------------------------------------------------------------------ animals
def bee(c, x, y, s, flip=False, angle=0.0, dust=True):
    """A honey bee in flight, seen from the side, about s long, with its head to the right."""
    q = put(x, y, s, flip, angle)
    for a, b in (((-0.02, 0.10), (-0.34, 0.52)), ((0.08, 0.12), (0.00, 0.58))):
        u = np.array(a)
        v = np.array(b)
        o = np.array([-(v - u)[1], (v - u)[0]]) * 0.24
        c.polygon(q(loop([u, u + 0.45 * (v - u) + o, v + 0.3 * o, v - 0.3 * o, u + 0.55 * (v - u) - o])), fill="white", color="ink", width=0.6)
    body = q(loop([(0.0, 0.02), (-0.14, 0.14), (-0.36, 0.10), (-0.52, -0.05), (-0.38, -0.15), (-0.14, -0.13)]))
    c.polygon(body, fill=tint("membrane", 0.45), color="ink", width=0.7)
    for u in (-0.14, -0.25, -0.36):
        c.spline(q([(u - 0.015, 0.125 + (u + 0.14) * 0.15), (u + 0.02, 0.0), (u - 0.015, -0.13)]), color="ink", width=1.6)
    c.polygon(q(sh.blob(0.17, 0.15, 0) + (0.08, 0.02)), fill=GREY, color="ink", width=0.7)
    c.polygon(q(sh.blob(0.10, 0.11, 0) + (0.29, -0.01)), fill=GREY, color="ink", width=0.7)
    c.polygon(q(sh.blob(0.035, 0.055, 0) + (0.31, 0.02)), fill="ink", color="ink", width=0.4)
    c.spline(q([(0.35, 0.07), (0.44, 0.12), (0.50, 0.06)]), color="ink", width=0.7)
    for u, v in ((0.12, 0.20), (0.04, 0.05), (-0.06, -0.06)):
        c.spline(q([(u, -0.10), (u + 0.02, -0.20), (v, -0.30)]), color="ink", width=0.8)
    if dust:
        for u, v in ((0.02, -0.03), (0.10, -0.08), (0.13, 0.05), (0.04, 0.08), (0.18, -0.02), (-0.20, -0.09), (0.08, 0.02), (-0.08, -0.08), (0.24, -0.07)):
            grain(c, *q([(u, v)])[0], 0.022 * s, width=0.3)


def bat(c, x, y, s, angle=0.0, color=GREY):
    """A small fruit bat in flight, seen from below, about s from wing tip to wing tip, with its head upward."""
    q = put(x, y, s, angle=angle)
    for m in (1, -1):
        def g(pts, m=m):
            return q(np.array(pts, float) * (m, 1))
        arm = [(0.06, 0.07), (0.17, 0.02), (0.27, 0.20)]
        tips = [(0.50, 0.10), (0.42, -0.10), (0.27, -0.15), (0.10, -0.17)]
        edge = [np.array(arm)]
        edge.append(curve([arm[2], (0.40, 0.19), tips[0]], 10))
        for a, b in zip(tips, tips[1:], strict=False):
            a, b = np.array(a), np.array(b)
            edge.append(curve([a, (a + b) / 2 + (-0.02, 0.055), b], 10))
        edge.append(np.array([(0.05, -0.10)]))
        c.polygon(g(np.vstack(edge)), fill=tint("ink", 0.62), color="ink", width=0.9)
        for e in tips[1:3]:
            c.path(g([arm[2], ((arm[2][0] + e[0]) / 2 + 0.02, (arm[2][1] + e[1]) / 2), e]), color="ink", width=0.5)
        c.path(g(arm), color="ink", width=1.2)
        c.path(g([arm[2], (0.265, 0.245)]), color="ink", width=1.0)
        c.path(g([(0.03, -0.14), (0.05, -0.21), (0.08, -0.22)]), color="ink", width=0.9)
    c.polygon(q(loop([(0.0, 0.12), (0.075, 0.05), (0.07, -0.06), (0.0, -0.16), (-0.07, -0.06), (-0.075, 0.05)])), fill=color, color="ink", width=0.8)
    for m in (1, -1):
        c.polygon(q(np.array([(0.02, 0.17), (0.065, 0.245), (0.068, 0.15)]) * (m, 1)), fill=color, color="ink", width=0.7)
    c.polygon(q(loop([(0.0, 0.265), (0.03, 0.235), (0.06, 0.16), (0.045, 0.10), (0.0, 0.085), (-0.045, 0.10), (-0.06, 0.16), (-0.03, 0.235)])), fill=color, color="ink", width=0.8)
    for m in (1, -1):
        c.circle(q([(0.027 * m, 0.185)])[0], 0.011 * s, fill="ink", color="ink", width=0.2)


# ------------------------------------------------------------------------------------------------ plants
def lobed_leaf(c, x, y, r, angle, fill=LEAF, width=0.8):
    """The broad leaf of a pumpkin: five shallow lobes and a notch at the stalk. The angle is the way of the middle lobe."""
    t = np.linspace(0, 2 * math.pi, 180, endpoint=False)
    k = np.zeros_like(t)
    for a, h in ((0, 0.28), (62, 0.20), (-62, 0.20), (122, 0.12), (-122, 0.12)):
        d = np.angle(np.exp(1j * (t - math.radians(a))))
        k = np.maximum(k, h * np.clip(1 - np.abs(d) / 0.62, 0, 1) ** 0.8)
    d = np.abs(np.angle(np.exp(1j * (t - math.pi))))
    rad = r * (0.74 + k - 0.52 * np.exp(-(d / 0.26) ** 2)) * (1 + 0.012 * np.sin(23 * t))
    q = put(x, y, 1, angle=angle)
    c.polygon(q(np.stack([rad * np.cos(t), 0.92 * rad * np.sin(t)], axis=1)), fill=fill, color="ink", width=width)
    for a, h in ((0, 0.88), (62, 0.74), (-62, 0.74), (122, 0.62), (-122, 0.62)):
        e = r * h * np.array([math.cos(math.radians(a)), 0.92 * math.sin(math.radians(a))])
        c.path(q([(-0.16 * r, 0), e]), color="white", width=0.9)
    return q([(-0.18 * r, 0)])[0]


def pea_curl():
    """The spiral of the keel of a bean flower, about 1 wide, from its foot at the left."""
    t = np.linspace(0, 1, 160)
    a = math.radians(-120) + t * math.radians(520)
    r = 0.42 - 0.27 * t
    return np.stack([r * np.cos(a), r * np.sin(a)], axis=1)
