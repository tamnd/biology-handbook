"""Helpers shared by the figures of P1, Chapter 13, "Plants sense and move". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
LEAF = tint("plastid", 0.50)
STEM = tint("plastid", 0.72)
SOFT = tint("plastid", 0.86)
SOIL = tint("ink", 0.70)
WATER = tint("water", 0.80)
CLAY = tint("ink", 0.84)
AUXIN = "accent"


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


def oval(x, y, a, b=0.0, angle=0.0, n=40):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def light(c, x0, x1, *ys, drop=0.0):
    """Arrows of light from x0 to x1 at the heights ys."""
    for y in ys:
        c.arrow((x0, y + drop / 2), (x1, y - drop / 2), color="muted", width=1.5)


def bent(x, y, low, arc, deg, top=0.0, start=90.0, n=80):
    """The middle line of a shoot from (x, y): `low` straight in the direction `start`, a bow of the length `arc` that turns by `deg` (plus = to the left), and `top` straight."""
    s = np.linspace(0, low + arc + top, n)
    a = np.radians(start + deg * np.clip((s - low) / max(arc, 1e-9), 0, 1))
    d = np.diff(s)
    m = (a[1:] + a[:-1]) / 2
    return np.stack([x + np.concatenate([[0], np.cumsum(d * np.cos(m))]), y + np.concatenate([[0], np.cumsum(d * np.sin(m))])], 1)


def turn(p):
    """The direction of the end of a line in degrees."""
    v = np.subtract(p[-1], p[-4])
    return math.degrees(math.atan2(v[1], v[0]))


def rod(c, p, wide, fill=STEM, width=0.9, spline=False):
    p = sh.resample(sh.spline(p, 16), n=60) if spline else np.asarray(p, float)
    c.polygon(sh.tube(p, wide), fill=fill, color="ink", width=width)
    return p


def sheath(c, p, wide, fill=SOFT, width=0.9, tip=1.5):
    """A coleoptile along the line p, from the base to a rounded tip."""
    p = np.asarray(p, float)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    left = (d[-1] - d) / (wide * tip)
    v = wide * np.sqrt(np.clip(1 - np.clip(1 - left, 0, 1) ** 2, 0.0, 1))
    n = sh.normals(p) * v[:, None] / 2
    c.polygon(np.vstack([p + n, (p - n)[::-1]]), fill=fill, color="ink", width=width)


def blade(c, at, angle, long, wide, fill=LEAF, veins=3, width=0.8, peak=0.34, stalk=0.0):
    """A flat leaf from its base at `at`, `long` by `wide`."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    at = np.asarray(at, float)
    if stalk:
        c.path([at, at + d * stalk], color="ink", width=1.4)
        at = at + d * stalk
    t = np.linspace(0, 1, 49)
    h = np.sin(math.pi * t ** (math.log(0.5) / math.log(peak))) ** 0.85 * wide / 2
    out = np.vstack([np.stack([t * long, h], 1), np.stack([t * long, -h], 1)[::-1][1:-1]])
    c.polygon(sh.place(out, at, angle), fill=fill, color="ink", width=width)
    if veins:
        c.path(sh.place([(0, 0), (long * 0.93, 0)], at, angle), color="ink", width=0.5)
    for k in range(veins):
        u = 0.06 + 0.60 * k / veins
        v = u + 0.22
        y = float(np.interp(v, t, h)) * 0.78
        for m in (1, -1):
            c.path(sh.place([(u * long, 0), (v * long, m * y)], at, angle), color="ink", width=0.35)


def three(c, at, angle, s):
    """A leaf of a grown bean: a stalk with three leaflets, s long."""
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    q = np.asarray(at, float) + d * 0.40 * s
    c.path([at, q], color="ink", width=1.1)
    for m in (62, -62):
        blade(c, q, angle + m, 0.46 * s, 0.30 * s, veins=0, width=0.7)
    blade(c, q + d * 0.08 * s, angle, 0.54 * s, 0.34 * s, veins=0, width=0.7)
    c.path([q, q + d * 0.10 * s], color="ink", width=1.1)


def pot(c, x, y, s):
    """A clay pot, s wide at the rim, that stands at the height y. The soil ends at y + 0.80 s."""
    c.polygon([(x - 0.33 * s, y), (x + 0.33 * s, y), (x + 0.44 * s, y + 0.66 * s), (x - 0.44 * s, y + 0.66 * s)], fill=CLAY, color="ink", width=0.9)
    c.rounded_rect(x - 0.50 * s, y + 0.62 * s, x + 0.50 * s, y + 0.82 * s, 0.02, fill=CLAY, color="ink", width=0.9)


def bean(c, p, s, wide=0.07):
    """A young bean on the middle line p: two single opposite leaves at the end, and a small bud."""
    rod(c, p, wide)
    a = turn(p)
    e = p[-1]
    blade(c, e, a + 74, 0.62 * s, 0.46 * s, stalk=0.13 * s)
    blade(c, e, a - 74, 0.62 * s, 0.46 * s, stalk=0.13 * s)
    for m in (16, -16):
        blade(c, e, a + m, 0.22 * s, 0.09 * s, veins=0, width=0.6, fill="plastid")


def dots(c, pts, r=0.026, color=AUXIN):
    for q in pts:
        c.circle(tuple(q), r, fill=color, color=None, n=14)


class Tissue:
    """A strip of cells along a line: s runs along the line from 0 to 1, u runs across from -1 (left of the way) to 1 (right)."""

    def __init__(self, p, wide, tip=1.0):
        self.p = np.asarray(p, float)
        d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(self.p, axis=0).T))])
        self.long = d[-1]
        self.t = d / d[-1]
        self.n = sh.normals(self.p)
        left = (d[-1] - d) / (wide * tip) if tip else np.ones(len(d))          # tip = 0: a flat cut end
        self.v = wide / 2 * np.sqrt(np.clip(1 - np.clip(1 - left, 0, 1) ** 2, 0, 1))
        k = len(self.p) // 2
        g = self.p[k + 1] - self.p[k]
        self.side = 1 if g[0] * self.n[k][1] - g[1] * self.n[k][0] < 0 else -1

    def at(self, s, u):
        f = lambda q: np.array([np.interp(s, self.t, q[:, 0]), np.interp(s, self.t, q[:, 1])])
        return f(self.p) + self.side * u * f(self.n) * np.interp(s, self.t, self.v)

    def edge(self, s0=0.0, s1=1.0, n=60):
        s = s0 + (s1 - s0) * (1 - (1 - np.linspace(0, 1, n)) ** 2)
        return np.array([self.at(q, -1) for q in s] + [self.at(q, 1) for q in s[::-1]])

    def draw(self, c, cols, rows, fill=SOFT, s0=0.0, s1=0.86, outer=0.9, inner=0.45):
        c.polygon(self.edge(), fill=fill, color="ink", width=outer)
        for u in np.linspace(-1, 1, cols + 1)[1:-1]:
            c.path([self.at(q, u) for q in np.linspace(s0, s1, 40)], color="ink", width=inner)
        for k, s in enumerate(np.linspace(s0, s1, rows + 1)[1:]):
            c.path([self.at(s, u) for u in np.linspace(-1, 1, 9)], color="ink", width=inner)


def coil(c, a, b, r, turns, hand=1, width=1.6, color="plastid", start=0.0, stop=1.0):
    """A coil seen from the side between a and b with the radius r. The strands in front are drawn over those behind."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = (b - a) / np.hypot(*(b - a))
    o = np.array([-d[1], d[0]])
    t = np.linspace(start, stop, int(turns * 40) + 1)
    f = 2 * math.pi * turns * t
    p = a + np.outer(t, b - a) + np.outer(-np.cos(f) * r, o)
    front = hand * np.sin(f) > 0
    for want, wide, col in ((False, width * 0.8, tint(color, 0.45)), (True, width + 1.4, "white"), (True, width, color)):
        k = 0
        while k < len(t) - 1:
            if (front[k] or front[k + 1]) == want:
                j = k
                while j < len(t) - 1 and (front[j] or front[j + 1]) == want:
                    j += 1
                c.path(p[k:j + 1], color=col, width=wide)
                k = j
            else:
                k += 1
    return p
