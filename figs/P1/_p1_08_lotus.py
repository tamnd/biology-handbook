"""The lotus flower of P1, Chapter 8: one cut in half and a small one for the maps. One unit of a drawing is one inch on the page."""

import math

import numpy as np

from _p1_08 import STEM, YELLOW, line, taper
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

PINK = tint("signal", 0.76)
ROSE = tint("signal", 0.60)


def petal(c, x, y, s, angle, wide=0.36, fill=PINK, bend=0.0):
    """A petal with its base at (x, y): broad, hollow, with a short point."""
    half = sh.spline([(0.0, 0.03), (0.15, 0.55), (0.45, 1.0), (0.75, 0.80), (0.93, 0.28), (1.0, 0.0)], 8)
    p = np.vstack([half, (half * [1, -1])[::-1][1:-1]]) * [1, wide]
    p[:, 1] += bend * p[:, 0] ** 2
    c.polygon(sh.place(p, (x, y), angle, s), fill=fill, color="signal", width=0.8)
    for v in (-0.5, 0.0, 0.5):
        u = np.linspace(0.12, 0.86, 12)
        k = np.stack([u, v * wide * np.sin(np.pi * u) + bend * u**2], 1)
        c.path(sh.place(k, (x, y), angle, s), color="signal", width=0.35)


def cone(c, x, y, s, pits=3):
    """The receptacle cut in half: a cone with a flat top, narrow end at (x, y), s high."""
    c.polygon([(x - 0.24 * s, y), (x + 0.24 * s, y), (x + 0.62 * s, y + 0.92 * s), (x + 0.58 * s, y + s), (x - 0.58 * s, y + s), (x - 0.62 * s, y + 0.92 * s)], fill=YELLOW, color="ink", width=1.0)
    for k in range(pits):
        u = x + (k - (pits - 1) / 2) * 0.92 * s / pits
        r = 0.105 * s
        c.polygon(sh.blob(r, 1.7 * r, 0, n=30) + np.array([u, y + s - 1.15 * r]), fill=tint("plastid", 0.60), color="ink", width=0.7)
        c.segment((u, y + s + 0.5 * r), (u, y + s + 1.3 * r), color="ink", width=1.4)


def small_lotus(c, x, y, s):
    line(c, (x, y), (x, y + 0.16 * s), color=STEM, width=2.0)
    b = y + 0.14 * s
    for a in (150, 30, 128, 52, 108, 72, 90):
        petal(c, x, b, 0.92 * s, a, wide=0.25, fill=PINK if a in (150, 30, 108, 72) else ROSE)


def cut_lotus(c, x, y, s):
    """A flower that begins to open, cut in half; (x, y) is the top of the stalk, s the height of the petals."""
    line(c, (x, y - 0.36 * s), (x + 0.01, y - 0.15 * s), (x, y + 0.02), color=STEM, width=7.0)
    for m in (1, -1):
        petal(c, x + m * 0.05 * s, y, 0.90 * s, 90 - m * 58, wide=0.22, fill=PINK, bend=m * 0.20)
    for m in (1, -1):
        petal(c, x + m * 0.05 * s, y, 0.98 * s, 90 - m * 36, wide=0.24, fill=ROSE, bend=m * 0.12)
    for m in (1, -1):
        petal(c, x + m * 0.05 * s, y + 0.02 * s, 1.02 * s, 90 - m * 13, wide=0.26, fill=PINK)
    r = 0.34 * s
    for m in (1, -1):
        for k in range(6):
            a = math.radians(90 - m * (30 + 7.0 * k))
            q = np.array([x + m * 0.22 * r, y + 0.05 * r])
            e = q + r * (1.55 - 0.06 * k) * np.array([math.cos(a), math.sin(a)])
            line(c, q, (q + e) / 2 + np.array([m * 0.02 * s, 0.0]), e, color="ink", width=0.6)
            d = (e - q) / np.hypot(*(e - q))
            c.segment(e - 0.42 * r * d, e, color="wall", width=3.0)
    cone(c, x, y, r)
