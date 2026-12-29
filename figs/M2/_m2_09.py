"""Helpers of the figures of M2, Chapter 9. One unit of a canvas is one inch on paper (call inch(c) first).

Sugar is blue (series1). The carbon, the units or the share that the figure speaks about is orange (series2). Enzymes
are plum, a phosphate is a disc marked P, and a coin with three dots is one ATP or GTP (shapes of _m2_map)."""

import math

import numpy as np
from _m2_map import coin
from bhb.figlib import BACK, FILL, MARK, Canvas
from bhb.figlib import tint as mix

ENZ, SUGAR, HOT, P_DISC, BLOOD = "protein", "series1", "series2", "energy", "#B91C1C"


def tint(color, k=0.85):
    """A tint with the share k of white. A hex colour is mixed here, because TeX cannot mix one many times."""
    if not color.startswith("#"):
        return mix(color, k)
    return "#" + "".join(f"{round(v + (255 - v) * k):02X}" for v in (int(color[i : i + 2], 16) for i in (1, 3, 5)))


def inch(c, k=1.0):
    """Fix the scale of the canvas: one unit is one inch, or k inches where a strip has to fit the line."""
    c.scale_for = lambda width, height: (2.54 * k, 2.54 * k)
    return c


class Part(Canvas):
    """A part of a canvas with its own origin (and scale s): the point p of the part lies at `at` + s p."""

    def __init__(self, c, at=(0.0, 0.0), s=1.0):
        super().__init__()
        self.base, self.at, self.s, self.items = c, np.asarray(at, float), s, c.items

    def P(self, p):
        return self.base.P(self.at + np.asarray(p, float) * self.s)

    def circle(self, c, r, **kw):
        return self.base.circle(self.at + self.s * np.asarray(c, float), r * self.s, **kw)

    def arc(self, c, r, a0, a1, **kw):
        return self.base.arc(self.at + self.s * np.asarray(c, float), r * self.s, a0, a1, **kw)

    def rounded_rect(self, x0, y0, x1, y1, r, **kw):
        (x, y), s = self.at, self.s
        return self.base.rounded_rect(x + s * x0, y + s * y0, x + s * x1, y + s * y1, r * s, **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def phosphate(c, p, r=0.085):
    """A phosphate group as a disc with its letter."""
    c.circle(p, r, fill=tint(P_DISC, 0.7), color="ink", width=0.7, layer=MARK)
    c.label(p, r"\mathrm{P}", pos="center")


def carbon(c, p, n=None, hot=False, r=0.085):
    """A carbon as a disc with its number: hot is orange."""
    c.circle(p, r, fill=tint(HOT, 0.45) if hot else tint(SUGAR, 0.82), color="ink", width=0.7, layer=MARK)
    if n is not None:
        c.label(p, str(n), pos="center")


def chain(c, p, n=3, pitch=0.21, hot=(), r=0.085):
    """A row of n numbered carbons from p on. hot has the numbers of the marked ones."""
    pts = [(p[0] + i * pitch, p[1]) for i in range(n)]
    c.segment(pts[0], pts[-1], color="ink", width=1.0)
    for i, q in enumerate(pts, 1):
        carbon(c, q, i, i in hot, r)
    return pts


def hexagon(c, p, r=0.1, fill=None, color="ink", width=0.7, layer=MARK):
    """One glucose unit as a hexagon."""
    pts = [(p[0] + r * math.cos(math.radians(60 * k)), p[1] + r * math.sin(math.radians(60 * k))) for k in range(6)]
    c.path(pts, closed=True, fill=fill or tint(SUGAR, 0.7), color=color, width=width, layer=layer)


def money(c, p, n, sign, r=0.07, gap=0.16):
    """A sign and n coins in a row, the sign at p: "+" earned, "-" paid."""
    c.label(p, sign, pos="center")
    for i in range(n):
        coin(c, (p[0] + 0.15 + i * gap, p[1]), 3, r=r, word=None)


def enzyme(c, at, w=0.5, h=0.36, k=0.7, layer=FILL, turn=0):
    """An enzyme as a round plum body with a notch at its left side, or below with turn=90."""
    x, y = at
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    pts = [(-0.42, 0.30), (-0.25, 0.50), (0.15, 0.50), (0.46, 0.28), (0.50, -0.10), (0.30, -0.46), (-0.15, -0.50),
           (-0.42, -0.32), (-0.30, -0.10), (-0.22, 0.02), (-0.30, 0.14)]
    c.spline([(x + u * w * a - v * h * b, y + v * w * a + u * h * b) for a, b in pts], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, k),
             layer=layer)


def drop(c, p, r=0.3, k=0.86, layer=BACK, point=1.75):
    """A drop of blood: a round and the two lines that touch it, with a round point above."""
    x, y = p
    half = math.degrees(math.acos(1 / point))
    a = np.radians(np.linspace(90 + half, 450 - half, 60))
    left, right = ((x + s * r * math.sin(math.radians(half)), y + r / point) for s in (-1, 1))
    pts = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    tip = [np.array(right) + 0.86 * (np.array([x, y + point * r]) - right), np.array([x, y + point * r]),
           np.array(left) + 0.86 * (np.array([x, y + point * r]) - left)]
    pts += [tuple((1 - t) ** 2 * tip[0] + 2 * t * (1 - t) * tip[1] + t * t * tip[2]) for t in np.linspace(0, 1, 9)]
    c.path(pts, closed=True, color=BLOOD, width=1.0, fill=tint(BLOOD, k), layer=layer)


def moon(c, p, r=0.16):
    x, y = p
    out = [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.radians(np.linspace(61.4, 298.6, 36))]
    back = [(x + 0.42 * r + 0.88 * r * math.cos(a), y + 0.88 * r * math.sin(a)) for a in np.radians(np.linspace(273.8, 86.2, 30))]
    c.path(out + back, closed=True, color=None, fill="#F3E3A2", layer=MARK)
    c.path(out, color="ink", width=0.8, layer=MARK)
    c.path(back, color="ink", width=0.8, layer=MARK)


def clockwise(c, p, rx, ry, a0, a1, **kw):
    """An arc of an ellipse from the angle a0 down to a1 (degrees)."""
    t = np.radians(np.linspace(a0, a1, 50))
    c.path([(p[0] + rx * math.cos(a), p[1] + ry * math.sin(a)) for a in t], **kw)


def sun(c, p, r=0.12):
    x, y = p
    c.circle(p, r, color="ink", width=0.8, fill="#F6C94B", layer=MARK)
    for a in np.radians(np.arange(0, 360, 45)):
        c.segment((x + 1.35 * r * math.cos(a), y + 1.35 * r * math.sin(a)),
                  (x + 1.85 * r * math.cos(a), y + 1.85 * r * math.sin(a)), width=0.9)


def tree(c, at, radius, tiers=5, core=0.12, rings=True, width=1.1, hot=True):
    """The tiered model of glycogen, flat: tier n has 2^(n-1) chains, and each chain carries two of the next tier."""
    x, y = at
    step = (radius - core) / tiers
    R = [core + step * n for n in range(tiers + 1)]

    def at_(rr, a):
        return (x + rr * math.cos(a), y + rr * math.sin(a))

    ends = [math.pi / 2]
    c.path([at_(0, 0), at_(R[1], ends[0])], color=SUGAR, width=width)
    for n in range(2, tiers + 1):
        half, new = math.pi / 2 ** (n - 1), []
        col = HOT if hot and n == tiers else SUGAR
        for a in ends:
            for s in (1, -1):
                b = a + s * half
                f = np.linspace(0, 1, 16)
                c.path([at_(R[n - 1] + (R[n] - R[n - 1]) * t ** 1.3, a + (b - a) * (1 - (1 - t) ** 1.8)) for t in f],
                       color=col, width=width)
                new.append(b)
        ends = new
    if rings:
        for rr in R[1:]:
            c.circle((x, y), rr, color="light", width=0.5, layer=BACK)
    c.circle((x, y), core, fill=tint(ENZ, 0.5), color=ENZ, width=0.9, layer=MARK)
    return ends


def cube(c, p, a=0.13, part=1.0, fill=None):
    """A sugar cube seen from the front and a little from above, with its lower left corner at p; part < 1 is a slice."""
    x, y = p
    h, d = a * part, 0.32 * a
    kw = {"closed": True, "color": "ink", "width": 0.5, "layer": MARK}
    c.path([(x, y), (x + a, y), (x + a, y + h), (x, y + h)], fill=fill or "white", **kw)
    c.path([(x, y + h), (x + a, y + h), (x + a + d, y + h + d), (x + d, y + h + d)], fill=tint(SUGAR, 0.88), **kw)
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + h + d), (x + a, y + h)], fill=tint(SUGAR, 0.72), **kw)
