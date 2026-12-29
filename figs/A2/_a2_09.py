"""Helpers shared by the figures of A2, Chapter 9, "Blood". One unit of a drawing is one inch on the page."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

RED = tint("energy", 0.34)          # the inside of a red cell
RIM = "energy"
BLOOD = tint("energy", 0.30)        # packed red cells and mixed blood
PLASMA = tint("rna", 0.74)          # the straw colour of plasma
PLATE = tint("protein", 0.72)
PALE = tint("muted", 0.80)
WALL = tint("membrane", 0.72)
ROPE = "rna"
THREAD = "ink"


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


def disc(c, x, y, r, tilt=0.86, angle=0.0):
    """A red cell from its face, a little tilted."""
    c.polygon(oval(x, y, r, r * tilt, angle), fill=RED, color=RIM, width=0.8)
    c.polygon(oval(x, y, r * 0.42, r * 0.42 * tilt, angle), fill=tint("energy", 0.72), color=None)


def edge_on(c, x, y, r, angle=0.0):
    """A red cell from its edge, cut through the middle."""
    t = np.linspace(-math.pi / 2, math.pi / 2, 30)
    u = np.sin(t)
    v = np.cos(t) * (0.5 + 2.6 * u**2 - 1.45 * u**4)
    v = v / v.max() * 0.36 * r
    q = np.vstack([np.stack([u * r, -v], 1), np.stack([u * r, v], 1)[::-1][1:-1]])
    c.polygon(sh.place(q, (x, y), angle), fill=RED, color=RIM, width=0.8)


def plate(c, x, y, r, arms=0, seed=0, angle=0.0):
    """A platelet: a small pale disc, or with arms once it is switched on."""
    rs = np.random.default_rng(900 + seed)
    if arms:
        for k in range(arms):
            a = math.radians(angle) + 2 * math.pi * (k + 0.3 * rs.random()) / arms
            m = r * (1.55 + 0.35 * rs.random())
            c.path([(x + 0.7 * r * math.cos(a), y + 0.7 * r * math.sin(a)), (x + m * math.cos(a + 0.12), y + m * math.sin(a + 0.12))], color="protein", width=1.1)
        c.circle((x, y), r, fill=PLATE, color="protein", width=0.7)
    else:
        c.polygon(oval(x, y, r, 0.62 * r, angle), fill=PLATE, color="protein", width=0.7)


def tube(c, x, y, wide, layers, over=0.28, width=1.1):
    """A glass tube with a round bottom at (x, y). layers = [(height, fill)] from the bottom."""
    r = wide / 2
    a = np.radians(np.linspace(180, 360, 40))
    bowl = np.stack([x + r * np.cos(a), y + r + r * np.sin(a)], 1)
    z, first = y, True
    for h, fill in layers:
        top = z + h
        q = np.vstack([[(x - r, top)], bowl, [(x + r, top)]]) if first else np.array([(x - r, z), (x + r, z), (x + r, top), (x - r, top)])
        c.polygon(q, fill=fill, color=None)
        z, first = top, False
    c.path(np.vstack([[(x - r, z + over)], bowl, [(x + r, z + over)]]), color="ink", width=width)
    c.segment((x - r - 0.04, z + over), (x + r + 0.04, z + over), color="ink", width=width + 0.5)
    return z


def clock(c, x, y, r, hour, minute=0):
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((x + 0.84 * r * math.sin(a), y + 0.84 * r * math.cos(a)), (x + 0.94 * r * math.sin(a), y + 0.94 * r * math.cos(a)), color="ink", width=0.7)
    for turn, long, wide in (((hour + minute / 60) / 12, 0.48, 1.8), (minute / 60, 0.74, 1.1)):
        a = 2 * math.pi * turn
        c.segment((x, y), (x + long * r * math.sin(a), y + long * r * math.cos(a)), color="ink", width=wide)


def threads(c, x0, x1, y0, y1, n, seed=0, width=0.9, color=THREAD):
    """A net of n fibrin threads in a box."""
    rs = np.random.default_rng(seed)
    for _ in range(n):
        if rs.random() < 0.55:
            a, b = (x0, y0 + rs.random() * (y1 - y0)), (x1, y0 + rs.random() * (y1 - y0))
        else:
            a, b = (x0 + rs.random() * (x1 - x0), y0), (x0 + rs.random() * (x1 - x0), y1)
        m = ((a[0] + b[0]) / 2 + 0.05 * (rs.random() - 0.5), (a[1] + b[1]) / 2 + 0.05 * (rs.random() - 0.5))
        line(c, a, m, b, color=color, width=width)


def vessel(c, x0, x1, y0, y1, gap, thick=0.11, up=True):
    """A small vessel cut lengthwise from x0 to x1, with the lumen from y0 to y1 and a gap (a, b) in its upper wall."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=PLASMA, color=None)
    def wall(a, b, lo, hi, inner):
        c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill=WALL, color=None)
        c.segment((a, inner), (b, inner), color="membrane", width=1.8)
    wall(x0, x1, y0 - thick, y0, y0)
    wall(x0, gap[0], y1, y1 + thick, y1)
    wall(gap[1], x1, y1, y1 + thick, y1)


def ropes(c, x, y, thick, side):
    """Bare collagen at the edge of a gap; side is 1 when the ropes stick out to the right."""
    for k in range(4):
        v = y + thick * (0.12 + 0.25 * k)
        line(c, (x - side * 0.02, v), (x + side * 0.05, v + 0.02), (x + side * (0.09 + 0.02 * (k % 2)), v - 0.01), color=ROPE, width=1.6)


def heap(c, spots, r, arms=7):
    for k, (x, y) in enumerate(spots):
        plate(c, x, y, r, arms=arms, seed=k, angle=37 * k)
