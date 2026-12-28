"""Helpers shared by the figures of A1, Chapter 13, "Animals with a rod in the back". One unit of a drawing is one inch on the page.

The four shared parts of the chordates have the same look in each figure:

- the rod: strong brown with cross lines, like a roll of coins;
- the hollow nerve cord: blue, with a white line through its length;
- the slits: white ovals on the green wall of the throat;
- the tail behind the rear opening of the gut: a bracket below the body.
"""

import math

import numpy as np

from _layers import INNER, MIDDLE, OUTER
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.86)
ROD = tint("series2", 0.22)
BONE = tint("ink", 0.80)
DARK = tint("ink", 0.30)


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


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def put(x, y, s, angle=0.0, flip=False):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def curve(pts, n=160):
    """A smooth line through the points with n points at equal steps."""
    return sh.resample(sh.spline(pts, 24), n=n)


def round_end(t, d):
    """The width along a body with round ends, for t from 0 to 1."""
    return np.sqrt(np.clip(1 - np.clip(1 - np.minimum(t, 1 - t) / d, 0, 1) ** 2, 0, 1))


def taper(n, a=0.04, b=0.10):
    t = np.linspace(0, 1, n)
    return np.clip(np.minimum(t / a, (1 - t) / b), 0.05, 1) ** 0.5


def rod(c, pts, wide, step=0.075, width=0.7, a=0.02, b=0.12, flat=False):
    """The rod along a line, with cross lines at equal steps."""
    p = curve(pts)
    v = wide * (np.ones(len(p)) if flat else taper(len(p), a, b))
    nr = sh.normals(p) * v[:, None] / 2
    c.polygon(np.vstack([p + nr, (p - nr)[::-1]]), fill=ROD, color="ink", width=width)
    n = max(3, int(sh.length(p) / step))
    nr = sh.normals(p)
    for u in np.linspace(0, 1, n + 1)[1:-1]:
        k = int(u * (len(p) - 1))
        c.path([p[k] + nr[k] * v[k] / 2, p[k] - nr[k] * v[k] / 2], color="ink", width=0.5)


def cord(c, pts, wide, width=0.6, swell=None, flat=False):
    """The hollow nerve cord: a tube with a white line inside. swell=(a, b, f) makes the part from a to b wider by f."""
    p = curve(pts)
    t = np.linspace(0, 1, len(p))
    v = wide * (np.ones(len(p)) if flat else taper(len(p), 0.03, 0.08))
    if swell:
        a, b, f = swell
        v = v * (1 + (f - 1) * np.exp(-(((t - (a + b) / 2) / ((b - a) / 2)) ** 4)))
    nr = sh.normals(p) * v[:, None] / 2
    c.polygon(np.vstack([p + nr, (p - nr)[::-1]]), fill=OUTER, color="ink", width=width)
    q = p if flat else p[(t > 0.02) & (t < 0.96)]
    c.path(q, color="white", width=max(0.7, wide * 72 * 0.30))


def slit(c, x, y, a, b, angle=20, dashed=False, width=0.6):
    """One slit, a slanting oval 2a wide and 2b high."""
    p = oval(x, y, a, b, 28, -angle)
    if dashed:
        c.path(np.vstack([p, p[:1]]), color="ink", width=0.8, dash="dashed")
    else:
        c.polygon(p, fill="white", color="ink", width=width)


def bracket(c, a, b, drop=0.06, width=1.2):
    """A bracket below the line from a to b."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.hypot(*(b - a))
    n = np.array([d[1], -d[0]]) * drop
    c.path([a, a + n, b + n, b], color="ink", width=width)


# ------------------------------------------------------------------------------------------------ the three animals
LANCELET = [(-0.50, 0.012), (-0.40, 0.058), (-0.20, 0.082), (0.08, 0.082), (0.32, 0.058), (0.40, 0.062), (0.50, 0.0), (0.42, -0.050), (0.32, -0.050), (0.10, -0.075), (-0.18, -0.085), (-0.38, -0.066), (-0.46, -0.030)]
ANUS = 0.31


def small_bend(c, x, y, length, angle, wide):
    """A small body with a rod that is bent by its dark upper strip."""
    m = arc_line(length, angle, x, y)
    c.polygon(sh.tube(m, wide * round_end(np.linspace(0, 1, len(m)), 0.5 * wide / length)), fill=PALE, color="ink", width=0.9)
    for lo, hi, fill in ((0.17, 0.42, DARK), (-0.42, -0.17, MIDDLE)):
        c.polygon(band(m[6:-6], lo * wide, hi * wide), fill=fill, color="ink", width=0.6)
    rod(c, m[4:-4:6], 0.24 * wide, step=0.08)


def lancelet(c, x, y, s, angle=0.0, feelers=True, slits=11, fill=PALE):
    """A lancelet from the side with its head at the left, s long. Returns the function that places points."""
    q = put(x, y, s, angle)
    c.polygon(q(sh.spline(LANCELET, 10, closed=True)), fill=fill, color="ink", width=0.9)
    th = sh.spline([(-0.42, -0.012), (-0.30, -0.006), (-0.10, -0.006), (-0.06, -0.022), (-0.10, -0.050), (-0.28, -0.060), (-0.40, -0.044)], 8, closed=True)
    c.polygon(q(th), fill=INNER, color="ink", width=0.6)
    g = curve([(-0.08, -0.022), (0.05, -0.030), (0.20, -0.026), (ANUS, -0.052)])
    c.polygon(sh.tube(q(g), 0.020 * s * np.linspace(1, 0.7, len(g))), fill=INNER, color="ink", width=0.5)
    for k in range(slits):
        u = -0.375 + 0.265 * k / (slits - 1)
        p = q([(u, -0.031)])[0]
        slit(c, p[0], p[1], 0.0058 * s, 0.0185 * s, 24 - angle)
    rod(c, q([(-0.488, 0.012), (-0.30, 0.020), (0.10, 0.020), (0.485, 0.002)]), 0.027 * s)
    cord(c, q([(-0.43, 0.040), (-0.28, 0.051), (0.10, 0.051), (0.45, 0.024)]), 0.018 * s)
    if feelers:
        for v in (-0.030, -0.042, -0.054, -0.064):
            c.path(q([(-0.425, v * 0.9), (-0.475, v - 0.014)]), color="ink", width=0.9)
    return q


def larva(c, x, y, s, slits="dashed", angle=0.0, tail=True, knobs=True, fill=PALE):
    """A sea squirt larva with its head at the left. Returns the function that places points."""
    q = put(x, y, s, angle)
    if knobs:
        for v in (0.040, -0.004, -0.046):
            c.polygon(q(oval(-0.492, v, 0.018, 0.012)), fill=GREY, color="ink", width=0.5)
    if tail:
        fin = curve([(-0.26, 0.0), (0.0, 0.0), (0.5, 0.0)])
        t = np.linspace(0, 1, len(fin))
        c.polygon(sh.tube(q(fin), s * 0.115 * np.clip(1 - t**5, 0.0, 1) ** 0.5), fill="white", color="ink", width=0.6)
        c.polygon(sh.tube(q(fin[:148]), s * 0.082 * np.clip(1 - np.linspace(0, 1, 148) ** 7, 0.0, 1) ** 0.5), fill=fill, color="ink", width=0.6)
    c.polygon(q(oval(-0.355, 0.0, 0.135, 0.092)), fill=fill, color="ink", width=0.9)
    c.polygon(q(oval(-0.375, -0.026, 0.078, 0.038)), fill=INNER, color="ink", width=0.6)
    if slits:
        for u in (-0.40, -0.355):
            p = q([(u, -0.026)])[0]
            slit(c, p[0], p[1], 0.012 * s, 0.026 * s, 20, dashed=slits == "dashed")
    if tail:
        rod(c, q([(-0.25, -0.008), (0.0, -0.010), (0.47, -0.004)]), 0.038 * s)
        cord(c, q([(-0.40, 0.050), (-0.31, 0.050), (-0.22, 0.028), (0.0, 0.026), (0.45, 0.020)]), 0.017 * s, swell=(-0.02, 0.16, 1.9))
    for u, v, r in ((-0.385, 0.052, 0.010), (-0.345, 0.052, 0.012)):
        c.circle(q([(u, v)])[0], r * s, fill="ink", color=None)
    return q


def fish(c, x, y, s, fill=PALE):
    """A zebrafish embryo of two to three days with its head at the left."""
    q = put(x, y, s)
    fin = sh.spline([(-0.12, 0.080), (0.10, 0.098), (0.32, 0.088), (0.46, 0.060), (0.505, 0.012), (0.45, -0.045), (0.30, -0.062), (0.15, -0.050), (0.05, -0.02)], 8, closed=True)
    c.polygon(q(fin), fill="white", color="ink", width=0.6)
    c.polygon(q(oval(-0.19, -0.068, 0.150, 0.066)), fill=tint("series4", 0.72), color="ink", width=0.8)
    body = sh.spline([(-0.50, 0.000), (-0.475, 0.062), (-0.40, 0.098), (-0.28, 0.092), (-0.10, 0.076), (0.15, 0.060), (0.38, 0.036), (0.47, 0.012), (0.38, -0.012), (0.15, -0.034), (-0.05, -0.044), (-0.25, -0.046), (-0.38, -0.052), (-0.47, -0.040)], 8, closed=True)
    c.polygon(q(body), fill=fill, color="ink", width=0.9)
    g = curve([(-0.38, -0.026), (-0.18, -0.022), (0.05, -0.020), (0.128, -0.050)])
    c.polygon(sh.tube(q(g), s * np.linspace(0.040, 0.014, len(g))), fill=INNER, color="ink", width=0.5)
    for k in range(5):
        p = q([(-0.350 + 0.030 * k, -0.025)])[0]
        slit(c, p[0], p[1], 0.0062 * s, 0.0155 * s, 22)
    rod(c, q([(-0.29, 0.020), (0.0, 0.016), (0.45, 0.010)]), 0.029 * s)
    cord(c, q([(-0.455, 0.050), (-0.37, 0.070), (-0.26, 0.053), (0.0, 0.043), (0.42, 0.028)]), 0.018 * s, swell=(-0.02, 0.17, 2.0))
    c.circle(q([(-0.425, 0.018)])[0], 0.034 * s, fill="white", color="ink", width=0.8)
    c.circle(q([(-0.425, 0.018)])[0], 0.018 * s, fill="ink", color=None)
    return q


BAG = [(-0.17, 0.0), (-0.21, 0.18), (-0.22, 0.45), (-0.16, 0.70), (-0.11, 0.84), (-0.13, 0.98), (0.03, 0.98), (0.02, 0.84), (0.07, 0.74), (0.17, 0.80), (0.25, 0.70), (0.18, 0.56), (0.20, 0.35), (0.19, 0.14), (0.15, 0.0)]


def bag(c, x, y, s, angle=0.0, inside=True, fill=PALE, rim=True, flip=False):
    """A grown sea squirt with its foot at (x, y), s high. Returns the function that places points."""
    q = put(x, y, s, angle, flip)
    c.polygon(q(sh.spline(BAG, 8, closed=True)), fill=fill, color="ink", width=0.9)
    if inside:
        c.polygon(q(sh.spline([(-0.04, 0.80), (-0.13, 0.66), (-0.16, 0.45), (-0.11, 0.28), (-0.02, 0.24), (0.05, 0.34), (0.07, 0.52), (0.03, 0.70)], 8, closed=True)), fill=INNER, color="ink", width=0.6)
        for r, v in enumerate((0.36, 0.48, 0.60)):
            for k in range(4 if r else 3):
                p = q([(-0.105 + 0.045 * k + (0.012 if not r else 0), v)])[0]
                slit(c, p[0], p[1], 0.011 * s, 0.040 * s, -angle, width=0.5)
        g = curve([(-0.02, 0.25), (0.03, 0.12), (0.12, 0.16), (0.13, 0.36), (0.13, 0.62)])
        c.polygon(sh.tube(q(g), 0.045 * s), fill=INNER, color="ink", width=0.5)
    if rim:
        for a, b in (((-0.115, 0.985), (0.015, 0.985)), ((0.18, 0.80), (0.255, 0.705))):
            c.path(q([a, b]), color="series2", width=2.0)
    return q


# ------------------------------------------------------------------------------------------------ small signs for trees and maps
def fishlet(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.polygon(q(sh.spline([(-0.5, 0.0), (-0.30, 0.15), (0.0, 0.17), (0.28, 0.05), (0.28, -0.05), (0.0, -0.17), (-0.30, -0.15)], 8, closed=True)), fill=color, color=None)
    c.polygon(q([(0.22, 0.0), (0.5, 0.20), (0.42, 0.0), (0.5, -0.20)]), fill=color, color=None)
    c.circle(q([(-0.32, 0.04)])[0], 0.03 * s, fill="white", color=None)


def slip(c, x, y, s, color=GREY):
    q = put(x, y, s)
    c.polygon(q(sh.spline([(-0.5, 0.0), (-0.2, 0.10), (0.2, 0.09), (0.5, 0.0), (0.2, -0.09), (-0.2, -0.10)], 8, closed=True)), fill=color, color=None)
    for u in np.linspace(-0.3, 0.3, 7):
        c.path(q([(u + 0.03, 0.075), (u - 0.02, 0.0), (u + 0.03, -0.075)]), color="white", width=0.7)


def baglet(c, x, y, s, color=GREY):
    q = put(x, y - 0.5 * s, s)
    c.polygon(q(sh.spline(BAG, 8, closed=True)), fill=color, color=None)


def tree(c, tips, nodes, stem=0.16):
    """Lines of a tree on its side. tips are (x, y); nodes are (x, first child, second child), children being ('t', i) or ('n', i)."""
    at = []
    for x, a, b in nodes:
        ya, yb = (tips[k[1]] if k[0] == "t" else at[k[1]] for k in (a, b))
        at.append((x, (ya[1] + yb[1]) / 2))
        c.segment((x, ya[1]), (x, yb[1]), color="ink", width=1.4)
        for q in (ya, yb):
            c.segment((x, q[1]), q, color="ink", width=1.4)
    c.segment((at[-1][0] - stem, at[-1][1]), at[-1], color="ink", width=1.4)
    return at


def gain(c, x, y, r=0.07):
    c.circle((x, y), r, fill="series1", color="ink", width=0.6)


def loss(c, x, y, r=0.07):
    c.circle((x, y), r, fill="white", color="series1", width=1.8)


def old(c, x, y, r=0.065):
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=ROD, color="ink", width=0.6)


def arc_line(length, angle, x=0.0, y=0.0, n=80):
    """A line of the given length that turns by the angle in radians, with its middle at (x, y). angle > 0 lifts the ends."""
    t = np.linspace(-0.5, 0.5, n)
    if abs(angle) < 1e-6:
        return np.stack([x + length * t, np.full(n, y)], axis=1)
    r = length / angle
    return np.stack([x + r * np.sin(angle * t), y + r * (1 - np.cos(angle * t))], axis=1)


def band(mid, lo, hi):
    """The strip between the distances lo and hi from the line."""
    nr = -sh.normals(mid)
    return np.vstack([mid + nr * hi, (mid + nr * lo)[::-1]])


def degrees(a):
    return a * 180 / math.pi


__all__ = ["CODE", "INNER", "MIDDLE", "OUTER"]
