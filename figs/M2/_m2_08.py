"""Helpers of the figures of M2, Chapter 8, "Sugar from air". One unit of a drawing is one inch on the page.

A carbon atom is a disc, a phosphate group a small disc with P. The carbon that came in with carbon dioxide is full
(accent). The map and the shapes of the carriers come from `_m2_map.py`."""

import math

import numpy as np
from _m2_map import coin, inch, metabolic_map, square  # noqa: F401
from bhb.figlib import BACK, tint

GREY, PALE = "#B3B9C2", "#F4F5F7"
LEAF, DARKLEAF = "#CFE3D3", "#3E8A5F"


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def carbon(c, p, hot=False, r=0.07, n="", soft=False):
    """A carbon atom: full when it came in as carbon dioxide."""
    fill = "accent" if hot else "white"
    c.circle(p, r, n=32, fill=fill, color="accent" if hot else "ink", width=0.9, layer=5)
    if n:
        c.label(p, f"{n}", pos="center", color="white" if hot else "ink")


def phosphate(c, p, r=0.085):
    c.circle(p, r, n=32, fill=tint("energy", 0.75), color="energy", width=0.8, layer=5)
    if r >= 0.08:
        c.label(p, r"\mathrm{P}", pos="center")


def sugar(c, x, y, n, hot=(), head=False, tail=False, step=0.17, r=0.07, up=False, number=False, pr=0.085):
    """A chain of n carbon atoms from (x, y): to the right, or downward with up=True (carbon 1 is on top). `hot` are
    the numbers of the full ones; head and tail draw a phosphate at carbon 1 and at the last carbon."""
    d = np.array([0.0, -1.0]) if up else np.array([1.0, 0.0])
    at = [np.array([x, y]) + k * step * d for k in range(n)]
    gap = r + pr + 0.035
    ends = [at[0] - gap * d] * head + [at[-1] + gap * d] * tail
    first, last = (ends[0] if head else at[0]), (ends[-1] if tail else at[-1])
    if len(at) > 1 or ends:
        c.segment(first, last, width=1.1, layer=2)
    for p in ends:
        phosphate(c, p, pr)
    for k, p in enumerate(at):
        carbon(c, p, k + 1 in hot, r, k + 1 if number else "")
    return at


def bend(c, p, q, up=0.2, arrow="->", **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, arrow=arrow, **kw)


def turn(c, x, y, r, a0, a1, arrow="->", **kw):
    """An arrow round (x, y) from the angle a0 to a1 in degrees; a1 below a0 is clockwise."""
    t = np.radians(np.linspace(a0, a1, 40))
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), arrow=arrow, **kw)


def sun(c, x, y, r=0.13):
    c.circle((x, y), r, n=40, fill="#F2C14E", color="#B98518", width=0.9)
    for k in range(8):
        a = math.radians(45 * k + 22.5)
        d = np.array([math.cos(a), math.sin(a)])
        c.segment(np.array([x, y]) + 1.4 * r * d, np.array([x, y]) + 1.85 * r * d, color="#B98518", width=1.0)


def moon(c, x, y, r=0.14):
    t = np.radians(np.linspace(55, 305, 40))
    out = np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)
    h, k = r * math.sin(math.radians(55)), r * math.cos(math.radians(55))
    s = np.linspace(-1, 1, 24)
    cut = np.stack([x + k - 0.95 * r * np.sqrt(1 - s**2 * 0.999), y + h * s], axis=1)
    c.path(np.concatenate([out, cut]), closed=True, fill="#D9DCE6", color="ink", width=0.8)


class Plot:
    """A plain frame for data: the corner (x0, y0), the size in inches, and the ranges of the data."""

    def __init__(self, c, x0, y0, w, h, xr, yr):
        self.c, self.x0, self.y0, self.w, self.h, self.xr, self.yr = c, x0, y0, w, h, xr, yr
        c.path([(x0, y0 + h), (x0, y0), (x0 + w, y0)], width=1.0)

    def at(self, x, y):
        (a, b), (p, q) = self.xr, self.yr
        return (self.x0 + self.w * (x - a) / (b - a), self.y0 + self.h * (y - p) / (q - p))

    def ticks(self, xs=(), ys=()):
        for x in xs:
            p = self.at(x, self.yr[0])
            self.c.segment(p, (p[0], p[1] - 0.05), width=0.8)
            self.c.label((p[0], p[1] - 0.05), str(x).replace("-", "{-}"), pos="below", gap=1.5)
        for y in ys:
            p = self.at(self.xr[0], y)
            self.c.segment(p, (p[0] - 0.05, p[1]), width=0.8)
            self.c.label((p[0] - 0.05, p[1]), str(y), pos="left", gap=1.5)

    def series(self, rows, color="ink", full=True, dash="solid", width=1.3, r=0.04):
        pts = [self.at(x, y) for x, y in rows]
        self.c.path(pts, color=color, width=width, dash=dash)
        for p in pts:
            self.c.circle(p, r, n=20, fill=color if full else "white", color=color, width=1.0, layer=5)
        return pts
