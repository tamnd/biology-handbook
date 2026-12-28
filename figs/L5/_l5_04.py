"""Helpers shared by the figures of L5, Chapter 4, "Time and place": small animals seen from the side or from above, a clock,
the ring of a day. Shapes were set by eye; no photograph was traced. Sizes are in the units of the canvas."""

import numpy as np

from _l5_07 import DARK, FAINT, GREEN, GREY, PALE, RED, SKY, SOFT, WOOD, closed, lines, oval, put, w  # noqa: F401
from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

NIGHT = tint("ink", 0.80)


def flip(pts):
    return [(-x, y) for x, y in pts]


def moth(c, x, y, s, fill="accent", detail=False):
    """A moth at rest from above, wings spread, s the span of the wings."""
    fore = [(0.03, 0.10), (0.20, 0.22), (0.46, 0.27), (0.50, 0.21), (0.40, 0.03), (0.22, -0.02), (0.04, 0.0)]
    hind = [(0.04, 0.02), (0.22, 0.0), (0.35, -0.07), (0.33, -0.20), (0.18, -0.25), (0.05, -0.12)]
    for part in (hind, fore):
        for q in (part, flip(part)):
            c.polygon(np.array(sh.spline(q, 8, closed=True)) * s + (x, y), fill=fill, color="white" if not detail else "ink", width=0.5)
    if detail:
        for q in (1, -1):
            c.circle((x + 0.27 * q * s, y + 0.13 * s), 0.035 * s, color="ink", width=0.6, fill="white", n=16)
            c.spline([(x + q * a * s, y + b * s) for a, b in ((0.40, 0.25), (0.37, 0.15), (0.34, 0.03))], color="ink", width=0.5)
            c.spline([(x + q * a * s, y + b * s) for a, b in ((0.30, -0.06), (0.26, -0.14), (0.16, -0.19))], color="ink", width=0.5)
    c.polygon(oval(x, y - 0.03 * s, 0.045 * s, 0.17 * s), fill=DARK, color=None)
    for q in (1, -1):
        c.spline([(x + q * a * s, y + b * s) for a, b in ((0.015, 0.13), (0.07, 0.24), (0.16, 0.31))], color=DARK, width=0.7)


def bat(c, x, y, s, fill=DARK):
    """A flying bat from the front, s the span."""
    half = [(0.0, 0.10), (0.05, 0.06), (0.16, 0.13), (0.27, 0.20), (0.40, 0.13), (0.50, -0.04), (0.41, 0.00), (0.33, -0.09), (0.25, -0.02),
            (0.16, -0.12), (0.09, -0.06), (0.0, -0.17)]
    c.polygon(np.array(half + flip(half)[::-1][1:]) * s + (x, y), fill=fill, color=None)
    c.polygon(np.array([(-0.055, 0.08), (-0.05, 0.19), (-0.015, 0.13), (0.015, 0.13), (0.05, 0.19), (0.055, 0.08)]) * s + (x, y), fill=fill, color=None)


def bee(c, x, y, s):
    """A honeybee from the side, s its length."""
    c.polygon(oval(x - 0.02 * s, y + 0.27 * s, 0.10 * s, 0.24 * s, angle=35), fill="white", color=GREY, width=0.6)
    c.polygon(oval(x + 0.12 * s, y + 0.25 * s, 0.08 * s, 0.20 * s, angle=10), fill="white", color=GREY, width=0.6)
    c.polygon(oval(x - 0.22 * s, y - 0.02 * s, 0.28 * s, 0.15 * s, angle=8), fill=tint(WOOD, 0.35), color=DARK, width=0.6)
    for k in (-0.36, -0.24, -0.12):
        c.segment((x + k * s, y + 0.10 * s), (x + (k + 0.03) * s, y - 0.14 * s), color=DARK, width=1.3)
    c.polygon(oval(x + 0.14 * s, y + 0.02 * s, 0.16 * s, 0.15 * s), fill=DARK, color=None)
    c.polygon(oval(x + 0.36 * s, y, 0.09 * s, 0.11 * s), fill=DARK, color=None)
    for k in (0.04, 0.14, 0.24):
        c.path([(x + k * s, y - 0.10 * s), (x + (k + 0.03) * s, y - 0.21 * s), (x + (k - 0.02) * s, y - 0.31 * s)], color=DARK, width=0.7)


def cat(c, x, y, s, fill=DARK):
    """A walking cat from the side, head at the right, s the length without the tail, feet on y."""
    body = sh.tube(sh.spline([(-0.40, 0.42), (-0.2, 0.46), (0.05, 0.44), (0.28, 0.47)], 8), np.full(25, 0.21))
    head = oval(0.41, 0.56, 0.115, 0.10)
    ears = [[(0.33, 0.60), (0.335, 0.74), (0.42, 0.64)], [(0.42, 0.64), (0.49, 0.74), (0.505, 0.59)]]
    legs = [[(-0.44, 0.45), (-0.30, 0.45), (-0.36, 0.22), (-0.42, 0.02), (-0.36, 0.0), (-0.48, 0.0), (-0.45, 0.22)],
            [(-0.32, 0.42), (-0.20, 0.42), (-0.24, 0.20), (-0.20, 0.0), (-0.28, 0.0), (-0.31, 0.2)],
            [(0.16, 0.42), (0.28, 0.42), (0.23, 0.20), (0.21, 0.0), (0.13, 0.0), (0.17, 0.2)],
            [(0.27, 0.42), (0.37, 0.44), (0.36, 0.20), (0.42, 0.0), (0.33, 0.0), (0.29, 0.2)]]
    tail = sh.tube(sh.spline([(-0.42, 0.48), (-0.58, 0.44), (-0.70, 0.52), (-0.74, 0.70)], 8), np.full(25, 0.05))
    for part in [body, head, tail, *ears, *legs]:
        c.polygon(np.array(part) * s + (x, y), fill=fill, color=fill, width=0.3)


def clock(c, x, y, r, hour, minute, color="ink"):
    c.circle((x, y), r, color=color, width=1.0, fill="white", n=60)
    for k in range(12):
        a = np.radians(30 * k)
        c.segment((x + 0.86 * r * np.cos(a), y + 0.86 * r * np.sin(a)), (x + 0.96 * r * np.cos(a), y + 0.96 * r * np.sin(a)), color=color, width=0.7)
    for turn, long, wide in (((hour % 12 + minute / 60) / 12, 0.5, 2.0), (minute / 60, 0.76, 1.3)):
        a = np.radians(90 - 360 * turn)
        c.segment((x, y), (x + long * r * np.cos(a), y + long * r * np.sin(a)), color=color, width=wide)


def hour_point(x, y, r, h):
    """The point of the hour h on a ring of 24 hours, noon at the top, time running with the clock."""
    a = np.radians(90 - 15 * (np.asarray(h, float) - 12))
    return np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=-1)


def flower(c, x, y, r, fill="white", heart="accent"):
    for k in range(5):
        a = np.radians(90 + 72 * k)
        c.polygon(oval(x + 0.6 * r * np.cos(a), y + 0.6 * r * np.sin(a), 0.42 * r, 0.34 * r, angle=90 + 72 * k), fill=fill, color=DARK, width=0.6)
    c.circle((x, y), 0.2 * r, color=None, fill=heart, n=16)


def pin(c, x, y, s, fill="accent"):
    """A map pin with its tip at (x, y) and the height s."""
    t = np.radians(np.linspace(-25, 205, 40))
    r = 0.31 * s
    c.polygon([(x, y)] + [(x + r * np.cos(a), y + 0.69 * s + r * np.sin(a)) for a in t], fill=fill, color=None)
    c.circle((x, y + 0.69 * s), 0.12 * s, color=None, fill="white", n=20)


def ask(c, x, y, s, color="accent"):
    """A drawn question mark of the height s, its middle at (x, y)."""
    p = [(-0.20, 0.27), (-0.10, 0.45), (0.10, 0.46), (0.22, 0.28), (0.13, 0.08), (0.01, -0.05), (0.0, -0.20)]
    c.spline([(x + a * s, y + b * s) for a, b in p], color=color, width=2.2)
    c.circle((x, y - 0.42 * s), 0.07 * s, color=None, fill=color, n=20)
