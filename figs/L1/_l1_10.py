"""Helpers shared by the figures of L1, Chapter 10, "Living in and with others".

Drawings are made in inches. The guest of a figure (worm, tick, alga that stands heat, fungus) is in the accent; hosts are in
grey and brown tints; plants are in a tint of the colour of the chloroplasts. An animal is about one unit long in its own units
and is placed with a point (x, y) and a scale s."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))

LINE = 0.165                       # the distance of two lines of a label, in inches
SKIN = tint("ink", 0.72)           # a buffalo or an elephant
PALE = tint("ink", 0.88)
BROWN = tint("membrane", 0.45)     # a grouse, a trunk
SOIL = tint("membrane", 0.78)
SEA = tint("water", 0.86)
LEAF = tint("plastid", 0.45)
CROWN = tint("plastid", 0.68)
GUEST = "accent"
EXTRACT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))), "tit-ticks", "extract")


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - LINE * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def lead(c, *pts, width=0.6):
    c.path(list(pts), color="ink", width=width)


def oval(x, y, a, b=0.0, n=40):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def polar(x, y, r, deg):
    return np.array([x + r * math.cos(math.radians(deg)), y + r * math.sin(math.radians(deg))])


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xgap=16.0, over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")


def birds_by_ticks(year):
    """Number of birds for each number of ticks, from the open list of Rollins and others."""
    with open(os.path.join(EXTRACT, "birds-by-ticks.csv")) as f:
        return {int(r["ticks"]): int(r["birds"]) for r in csv.DictReader(f) if int(r["year"]) == year}


# ------------------------------------------------------------------------------------------------ mammals
def buffalo(c, x, y, s, width=0.9, fill=SKIN, tail=True):
    """A water buffalo from the side, head to the right; (x, y) is on the ground under its middle, s about its length."""
    def p(pts):
        return at(pts, x, y, s)
    far = tint("ink", 0.60)
    for leg in ([(0.20, 0.24), (0.29, 0.24), (0.275, 0.10), (0.285, 0.0), (0.215, 0.0), (0.225, 0.10)],
                [(-0.36, 0.28), (-0.22, 0.26), (-0.265, 0.13), (-0.245, 0.0), (-0.315, 0.0), (-0.32, 0.13)]):
        c.polygon(p(leg), fill=far, color="ink", width=width * 0.8)
    if tail:
        c.spline(p([(-0.485, 0.50), (-0.53, 0.40), (-0.525, 0.24)]), color="ink", width=width * 1.3)
        c.polygon(p([(-0.545, 0.25), (-0.505, 0.25), (-0.515, 0.13), (-0.535, 0.13)]), fill="ink", color="ink", width=0.4)
    c.spline(p([(-0.49, 0.50), (-0.42, 0.585), (-0.20, 0.575), (0.05, 0.59), (0.22, 0.625), (0.36, 0.595), (0.47, 0.60), (0.555, 0.55), (0.625, 0.42),
                (0.665, 0.335), (0.645, 0.275), (0.58, 0.28), (0.50, 0.36), (0.43, 0.345), (0.37, 0.27), (0.30, 0.21), (0.10, 0.165), (-0.15, 0.17),
                (-0.30, 0.215), (-0.46, 0.33)]), closed=True, fill=fill, color="ink", width=width)
    for leg in ([(0.285, 0.26), (0.385, 0.30), (0.365, 0.12), (0.378, 0.0), (0.30, 0.0), (0.312, 0.12)],
                [(-0.475, 0.36), (-0.32, 0.26), (-0.385, 0.14), (-0.365, 0.0), (-0.445, 0.0), (-0.452, 0.145)]):
        c.polygon(p(leg), fill=fill, color=None)
        c.path(p([leg[0], leg[5], leg[4], leg[3], leg[2], leg[1]]), color="ink", width=width)
    q = sh.spline(p([(0.475, 0.575), (0.43, 0.685), (0.32, 0.745), (0.20, 0.715)]), n=8)
    c.polygon(sh.tube(q, np.linspace(0.062, 0.012, len(q)) * s), fill=tint("ink", 0.45), color="ink", width=width * 0.8)
    c.spline(p([(0.45, 0.545), (0.38, 0.555), (0.335, 0.51), (0.40, 0.49)]), closed=True, fill=far, color="ink", width=width * 0.8)
    c.circle(p([(0.548, 0.475)])[0], 0.012 * s, fill="ink", color=None, n=12)
    c.circle(p([(0.642, 0.325)])[0], 0.008 * s, fill="ink", color=None, n=10)
    c.spline(p([(0.60, 0.285), (0.60, 0.305), (0.625, 0.31)]), color="ink", width=width * 0.6)


def elephant(c, x, y, wide, width=0.8, fill=SKIN, mirror=False, reach=False):
    """An elephant from the side, head to the right, on the ground at (x, y). With reach the trunk goes forward and up."""
    def p(pts):
        return at([((a - 12) / 116, b / 116) for a, b in pts], x, y, wide, 0.0, mirror)
    trunk = [(60, 44), (64, 28), (65, 12), (70, 7), (68, 2), (60, 3), (57, 14), (55, 26)]
    if reach:
        trunk = [(62, 48), (72, 48), (82, 58), (88, 60), (89, 54), (84, 50), (74, 38), (58, 32)]
    c.spline(p([(-40, 24), (-42, 42), (-34, 58), (-14, 65), (8, 62), (22, 60), (32, 66), (44, 66), (54, 58), *trunk, (49, 32), (40, 30), (34, 24),
                (33, 12), (33, 1), (26, 0), (19, 1), (18, 12), (16, 20), (2, 17), (-12, 19), (-15, 12), (-15, 1), (-22, 0), (-30, 1), (-32, 12)]),
             color="ink", width=width, closed=True, fill=fill)
    c.spline(p([(40, 58), (28, 60), (18, 50), (19, 36), (27, 28), (34, 36), (40, 44)]), color="ink", width=width * 0.9, closed=True, fill=tint("ink", 0.60))
    c.spline(p([(51, 34), (58, 25), (66, 26)]), color="white", width=width * 1.8)
    c.circle(p([(48, 52)])[0], 0.012 * wide, fill="ink", color=None, n=10)
    c.spline(p([(-41, 46), (-47, 34), (-46, 22)]), color="ink", width=width)


# ------------------------------------------------------------------------------------------------ birds
def egret(c, x, y, s, width=0.8):
    """A white cattle egret that bends to the ground a little; (x, y) is on the ground, s is its height."""
    def p(pts):
        return at(pts, x, y, s)
    for u in (-0.06, 0.05):
        c.path(p([(u, 0.36), (u + 0.02, 0.18), (u - 0.01, 0.0), (u + 0.09, 0.0)]), color="ink", width=width * 1.3)
    neck = sh.spline(p([(0.14, 0.52), (0.23, 0.62), (0.17, 0.75), (0.21, 0.86), (0.27, 0.88)]), n=8)
    c.polygon(sh.tube(neck, np.linspace(0.13, 0.075, len(neck)) * s), fill="white", color="ink", width=width)
    c.spline(p([(0.20, 0.54), (0.08, 0.61), (-0.12, 0.57), (-0.36, 0.38), (-0.14, 0.34), (0.10, 0.37)]), closed=True, fill="white", color="ink", width=width)
    c.spline(p([(0.05, 0.55), (-0.12, 0.47), (-0.32, 0.385)]), color="ink", width=width * 0.7)
    c.polygon(p([(0.31, 0.92), (0.50, 0.85), (0.31, 0.845)]), fill=tint("membrane", 0.2), color="ink", width=width * 0.8)
    c.polygon(p(oval(0.265, 0.885, 0.072, 0.052)), fill="white", color="ink", width=width)
    c.circle(p([(0.285, 0.897)])[0], 0.013 * s, fill="ink", color=None, n=10)


def tit(c, x, y, s, ticks=0, width=0.8, seed=1):
    """A great tit from the side, head to the right; (x, y) is the middle of the body, s its length. The ticks are dots."""
    def p(pts):
        return at(pts, x, y, s)
    for u in (0.0, 0.08):
        c.path(p([(u, -0.20), (u + 0.01, -0.36), (u + 0.08, -0.37)]), color="ink", width=width)
    c.polygon(p([(-0.26, 0.02), (-0.60, -0.06), (-0.58, -0.15), (-0.24, -0.09)]), fill=tint("ink", 0.45), color="ink", width=width * 0.8)
    c.spline(p([(0.36, 0.14), (0.31, 0.27), (0.17, 0.31), (0.05, 0.23), (-0.12, 0.13), (-0.30, 0.02), (-0.24, -0.12), (-0.05, -0.22), (0.14, -0.20), (0.27, -0.05)]),
             closed=True, fill=tint("ink", 0.90), color="ink", width=width)
    c.spline(p([(0.36, 0.15), (0.31, 0.27), (0.17, 0.31), (0.06, 0.235), (0.16, 0.225), (0.27, 0.215)]), closed=True, fill="ink", color="ink", width=width * 0.6)
    c.spline(p([(0.05, 0.13), (-0.12, 0.09), (-0.32, -0.04), (-0.16, -0.10), (0.02, -0.05)]), closed=True, fill=tint("ink", 0.62), color="ink", width=width * 0.8)
    c.polygon(p([(0.35, 0.19), (0.46, 0.155), (0.35, 0.13)]), fill="ink", color="ink", width=0.4)
    if ticks:
        g = np.random.default_rng(seed)
        spots = []
        while len(spots) < ticks:
            u, v = g.uniform(0.02, 0.30), g.uniform(-0.17, 0.19)
            if (u - 0.14) ** 2 / 0.022 + (v - 0.02) ** 2 / 0.036 < 1 and all((u - a) ** 2 + (v - b) ** 2 > 0.0042 for a, b in spots):
                spots.append((u, v))
        for q in p(spots):
            c.circle(q, 0.036 * s, fill=GUEST, color="white", width=0.3, n=12)


def grouse(c, x, y, s, worms=0, width=0.8, fill=BROWN, mirror=False, window=True):
    """A red grouse, head to the right; (x, y) is on the ground, s its length. The window in its body shows worms."""
    def p(pts):
        return at(pts, x, y, s, 0.0, mirror)
    for u in (-0.04, 0.08):
        c.path(p([(u, 0.16), (u + 0.01, 0.0), (u + 0.09, 0.0)]), color="ink", width=width * 1.5)
    c.polygon(p([(-0.36, 0.42), (-0.56, 0.44), (-0.54, 0.31), (-0.34, 0.27)]), fill=tint("ink", 0.45), color="ink", width=width * 0.8)
    c.spline(p([(0.44, 0.66), (0.38, 0.76), (0.26, 0.755), (0.20, 0.64), (0.08, 0.53), (-0.18, 0.51), (-0.42, 0.39), (-0.34, 0.22), (-0.10, 0.11), (0.14, 0.12),
                (0.30, 0.27), (0.34, 0.50)]), closed=True, fill=fill, color="ink", width=width)
    c.polygon(p([(0.43, 0.695), (0.53, 0.635), (0.42, 0.63)]), fill="ink", color="ink", width=0.4)
    c.circle(p([(0.35, 0.69)])[0], 0.022 * s, fill="ink", color=None, n=10)
    if window:
        q = p([(-0.02, 0.31)])[0]
        c.circle(q, 0.185 * s, fill="white", color="ink", width=width * 0.7, n=28)
        for k in range(worms):
            off = (k - (worms - 1) / 2) * 0.075
            c.spline(at([(-0.11, off - 0.012), (-0.05, off + 0.03), (0.03, off - 0.03), (0.11, off + 0.012)], q[0], q[1], s), color=GUEST, width=1.3 * width, cap="round")


# ------------------------------------------------------------------------------------------------ small animals
def bee(c, x, y, s, width=0.8, mirror=False, fill=tint("ink", 0.80)):
    """A bee from the side, s long, head to the right."""
    def p(pts):
        return at(np.asarray(pts) / 1.75 + [0.15, 0.05], x, y, s, 0.0, mirror)
    for a in (-0.2, 0.05, 0.3):
        c.path(p([(a, -0.2), (a + 0.05, -0.42), (a - 0.05, -0.55)]), color="ink", width=width * 0.8)
    c.spline(p([(-0.05, 0.05), (-0.3, 0.12), (-0.75, 0.05), (-1.05, -0.18), (-0.75, -0.3), (-0.3, -0.25), (-0.05, -0.12)]), closed=True, fill="white", color="ink", width=width)
    for a, hi, lo in ((-0.35, 0.12, -0.26), (-0.58, 0.1, -0.29), (-0.8, 0.02, -0.29)):
        c.path(p([(a, hi), (a - 0.04, (hi + lo) / 2), (a, lo)]), color="ink", width=width * 1.8)
    c.polygon(p(oval(0.12, -0.02, 0.26, 0.22)), fill=fill, color="ink", width=width)
    c.polygon(p(oval(0.5, -0.03, 0.15, 0.16)), fill=fill, color="ink", width=width)
    c.path(p([(0.58, 0.1), (0.68, 0.26), (0.82, 0.28)]), color="ink", width=width * 0.8)
    c.spline(p([(0.1, 0.18), (-0.1, 0.5), (-0.45, 0.68), (-0.6, 0.5), (-0.25, 0.24)]), closed=True, fill="white", color="ink", width=width * 0.8)


def ant(c, x, y, s, guard=True, angle=0.0, mirror=False, width=0.7):
    """An ant from the side, head to the right, s long. The guards are filled and the other kind is open."""
    def p(pts):
        return at(pts, x, y, s, angle, mirror)
    f = "ink" if guard else "white"
    for pts in ([(0.10, 0.0), (0.18, 0.08), (0.25, -0.22)], [(0.04, 0.0), (0.05, 0.10), (0.07, -0.22)], [(0.0, 0.0), (-0.10, 0.10), (-0.20, -0.22)]):
        c.path(p(pts), color="ink", width=width)
    for a in ((0.44, 0.24), (0.52, 0.14)):
        c.path(p([(0.31, 0.08), a, (a[0] + 0.10, a[1] - 0.08)]), color="ink", width=width * 0.9)
    c.polygon(p(oval(-0.30, 0.02, 0.20, 0.125, n=20)), fill=f, color="ink", width=width)
    c.polygon(p(oval(0.03, 0.02, 0.14, 0.075, n=16)), fill=f, color="ink", width=width)
    c.polygon(p(oval(0.27, 0.05, 0.105, 0.095, n=16)), fill=f, color="ink", width=width)


def fluke(c, x, y, s, angle=0.0, width=0.8, fill=tint("accent", 0.55)):
    """A liver fluke from above, s long: a flat leaf with a cone in front, two suckers and a branched gut."""
    def p(pts):
        return at(pts, x, y, s, angle)
    c.spline(p([(0.0, 0.50), (0.055, 0.42), (0.10, 0.36), (0.19, 0.27), (0.22, 0.05), (0.15, -0.28), (0.0, -0.50), (-0.15, -0.28), (-0.22, 0.05), (-0.19, 0.27),
                (-0.10, 0.36), (-0.055, 0.42)]), closed=True, fill=fill, color="ink", width=width)
    for m in (-1, 1):
        c.spline(p([(0.01 * m, 0.40), (0.05 * m, 0.24), (0.045 * m, -0.05), (0.03 * m, -0.38)]), color=GUEST, width=width)
        for v in (0.18, 0.06, -0.06, -0.18):
            wide = 0.16 if v > -0.1 else 0.10
            c.path(p([(0.048 * m, v), (wide * m, v - 0.05)]), color=GUEST, width=width * 0.8)
    c.circle(p([(0, 0.44)])[0], 0.025 * s, fill="white", color="ink", width=width * 0.8, n=14)
    c.circle(p([(0, 0.29)])[0], 0.038 * s, fill="white", color="ink", width=width * 0.8, n=16)


def curled_worm(c, x, y, r, turns=1.6, width=1.6):
    t = np.linspace(0.6, 2 * math.pi * turns, 70)
    q = r * t / t[-1]
    c.path(np.stack([x + q * np.cos(t), y + q * np.sin(t)], axis=1), color=GUEST, width=width)


def microbe(c, x, y, s, angle=0.0, hairs=True, width=0.7):
    """A round cell of the first stomach with a tuft of hairs."""
    if hairs:
        for a in (-0.16, 0.0, 0.16):
            c.spline(at([(a, 0.28), (a * 1.6, 0.44), (a * 1.6 + 0.07, 0.60)], x, y, s, angle), color="ink", width=width * 0.8)
    c.polygon(at(oval(0, 0, 0.26, 0.34, n=28), x, y, s, angle), fill=tint("accent", 0.62), color="ink", width=width)
    c.circle(at([(0.03, 0.02)], x, y, s, angle)[0], 0.08 * s, fill=GUEST, color=None, n=14)


# ------------------------------------------------------------------------------------------------ plants
def forest_tree(c, x, y, s, width=0.8, fill=CROWN, wide=1.0):
    """A tree on the ground at (x, y), s high."""
    c.polygon(at([(-0.045, 0), (0.045, 0), (0.03, 0.55), (-0.03, 0.55)], x, y, s), fill=BROWN, color="ink", width=width)
    c.spline(at([(-0.30 * wide, 0.50), (-0.36 * wide, 0.66), (-0.24 * wide, 0.84), (-0.06, 0.98), (0.14, 0.95), (0.30 * wide, 0.82), (0.37 * wide, 0.64), (0.26 * wide, 0.48),
                 (0.05, 0.44), (-0.12, 0.45)], x, y, s), closed=True, fill=fill, color="ink", width=width)


def leaf(c, x, y, s, angle, fill=LEAF, width=0.6, wide=0.30):
    """A leaf from its foot at (x, y), s long, at an angle to the horizontal."""
    c.spline(at([(0, 0), (0.35, wide / 2), (0.70, wide * 0.42), (1.0, 0), (0.70, -wide * 0.42), (0.35, -wide / 2)], x, y, s, angle), closed=True, fill=fill, color="ink", width=width)


def coffee(c, x, y, s, width=0.7):
    """A coffee shrub, s high, with pairs of leaves and round berries at the stem."""
    c.path(at([(0, 0), (0, 0.95)], x, y, s), color="ink", width=width * 2)
    for k, v in enumerate((0.22, 0.42, 0.62, 0.80)):
        long = 0.40 - 0.06 * k
        for m, a in ((1, 22), (-1, 158)):
            end = polar(x, y + v * s, long * 0.55 * s, a)
            c.segment((x, y + v * s), end, color="ink", width=width)
            leaf(c, *end, long * 0.75 * s, a - 8 * m, width=width * 0.8)
            leaf(c, x + m * 0.05 * s, y + v * s + 0.02 * s, long * 0.62 * s, a + 28 * m, width=width * 0.8)
    leaf(c, x, y + 0.92 * s, 0.24 * s, 75, width=width * 0.8)
    for v in (0.20, 0.40, 0.60):
        for u in (-0.055, 0.0, 0.055):
            c.circle((x + u * s, y + (v + 0.015) * s), 0.034 * s, fill="white", color="ink", width=width * 0.7, n=14)


def grass(c, x, y, s, width=0.9):
    """The blades of a grass plant from the ground at (x, y), s high."""
    for a, h in ((-0.42, 0.62), (-0.22, 0.86), (-0.04, 1.0), (0.15, 0.90), (0.36, 0.66)):
        q = sh.spline(np.array([(x + a * 0.08 * s, y), (x + a * 0.45 * s, y + h * 0.55 * s), (x + a * s, y + h * s)]), n=8)
        c.polygon(sh.tube(q, np.linspace(0.055, 0.008, len(q)) * s), fill=LEAF, color="ink", width=width * 0.6)


ROOTS = ([(0, 0), (-0.05, -0.30), (0.02, -0.62), (-0.03, -0.92)], [(0, -0.04), (-0.20, -0.22), (-0.34, -0.48), (-0.38, -0.72)], [(0, -0.04), (0.20, -0.20), (0.36, -0.44), (0.40, -0.70)])


def roots(c, x, y, s, width=2.0):
    for r in ROOTS:
        c.spline(at(r, x, y, s), color="ink", width=width, cap="round")


def threads(c, x, y, s, reach=0.40, seed=2, width=0.8):
    """The threads of a fungus that leave the roots of ROOTS; gives their ends."""
    g = np.random.default_rng(seed)
    ends = []
    for r in ROOTS:
        q = sh.spline(np.array(r), n=10)
        for k in range(5, len(q), 3):
            d = q[k] - q[k - 1]
            nrm = np.array([-d[1], d[0]]) / np.hypot(*d)
            for m in (-1, 1):
                h = reach * g.uniform(0.6, 1.0)
                a = q[k] + m * nrm * h * 0.5 + g.normal(0, 0.035, 2)
                b = q[k] + m * nrm * h + g.normal(0, 0.05, 2) - [0, 0.05]
                if b[1] > -0.06:
                    continue
                c.spline(at([q[k], a, b], x, y, s), color=GUEST, width=width, cap="round")
                e = (a + b) / 2 + m * nrm[::-1] * 0.10
                if e[1] < -0.06:
                    c.path(at([(a + b) / 2, e], x, y, s), color=GUEST, width=width * 0.8)
                ends.append(b)
    return ends


def flower(c, x, y, h, width=0.8, r=0.13):
    """A flower with a stem of height h from the ground at (x, y); gives the middle of its head."""
    c.spline([(x, y), (x + 0.02 * h, y + h * 0.5), (x, y + h)], color="ink", width=width * 1.6)
    leaf(c, x + 0.01, y + 0.25 * h, 0.34 * h, 35, width=width * 0.8)
    leaf(c, x + 0.01, y + 0.42 * h, 0.32 * h, 148, width=width * 0.8)
    for a in range(0, 360, 60):
        c.polygon(at(oval(0.62, 0, 0.40, 0.27, n=20), x, y + h, r, a), fill="white", color="ink", width=width * 0.8)
    c.circle((x, y + h), 0.34 * r, fill=tint("membrane", 0.2), color="ink", width=width * 0.8, n=18)
    return x, y + h


BRANCHES = [((0, 0), (0.0, 0.4), (-0.03, 0.72), (0.02, 1.02), 0.20), ((0, 0.25), (-0.25, 0.48), (-0.42, 0.62), (-0.5, 0.88), 0.16),
            ((0, 0.3), (0.24, 0.45), (0.4, 0.62), (0.48, 0.9), 0.16), ((-0.03, 0.6), (-0.14, 0.75), (-0.2, 0.86), (-0.2, 0.98), 0.12),
            ((0.02, 0.55), (0.14, 0.72), (0.23, 0.84), (0.24, 1.0), 0.12)]


def coral(c, x, y, s, fill=BROWN, edge=0.8, dash=None):
    """A branched coral with its foot at (x, y), about 1.1 s high, 1.1 s wide. With dash only a dashed outline round the fill."""
    outs = []
    for a in BRANCHES:
        p = sh.spline(np.array(a[:4]), n=8)
        outs.append(sh.tube(p, np.linspace(a[4] * 1.25, a[4], len(p))))
    if dash:
        for o in outs:
            c.path(at([*o, o[0]], x, y, s), color="ink", width=edge * 1.6, dash="dashed")
        for o in outs:
            c.polygon(at(o, x, y, s), fill=fill, color=None)
        return
    for o in outs:
        c.polygon(at(o, x, y, s), fill="ink", color="ink", width=edge * 2)
    for o in outs:
        c.polygon(at(o, x, y, s), fill=fill, color=None)
    for u, v in ((0.02, 0.98), (-0.48, 0.84), (0.46, 0.86), (0.03, 0.75), (-0.33, 0.57), (0.32, 0.56), (0.0, 0.45), (-0.02, 0.22)):
        c.circle((x + u * s, y + v * s), 0.030 * s, color="ink", width=0.5, fill="white", n=14)


def thorn_twig(c, x, y, s, bulbs=2, drops=2, width=0.8, places=3):
    """A twig from left to right, s long, with pairs of long thorns. Of the `places` some have a hollow swelling (bulbs), some a drop of nectar."""
    c.spline(at([(-0.5, -0.02), (0.0, 0.02), (0.5, 0.0)], x, y, s), color="ink", width=width * 3.2, cap="round")
    xs = np.linspace(-0.32, 0.32, places)
    for k, u in enumerate(xs):
        big = k < bulbs
        for m, a in ((-1, 118), (1, 62)):
            foot = at([(u + (0.03 * m if big else 0), 0.02)], x, y, s)[0]
            tip = polar(*foot, 0.30 * s, a)
            c.polygon([foot + [-0.012 * s, 0], tip, foot + [0.012 * s, 0]], fill="white", color="ink", width=width * 0.8)
        if big:
            c.polygon(at(oval(u, 0.075, 0.095, 0.075, n=24), x, y, s), fill=tint("membrane", 0.35), color="ink", width=width)
            c.circle(at([(u + 0.035, 0.075)], x, y, s)[0], 0.016 * s, fill="ink", color=None, n=10)
        if k < drops:
            q = at([(u + 0.16, -0.06)], x, y, s)[0]
            c.polygon([q + [0, 0.045 * s], q + [0.026 * s, -0.008 * s], q + [0.0, -0.032 * s], q + [-0.026 * s, -0.008 * s]], fill="water", color="ink", width=width * 0.6)


def thorn_tree(c, x, y, s, bare=False, width=0.8):
    """A low tree with an open crown, s high."""
    c.polygon(at([(-0.045, 0), (0.045, 0), (0.025, 0.55), (-0.025, 0.55)], x, y, s), fill=BROWN, color="ink", width=width)
    arms = [(-0.36, 0.78), (-0.16, 0.92), (0.05, 0.97), (0.22, 0.90), (0.38, 0.76)]
    for a in arms:
        c.spline(at([(0, 0.42), (a[0] * 0.45, 0.66), a], x, y, s), color="ink", width=width * 1.5)
        if bare:
            c.path(at([(a[0] * 0.7, 0.42 + (a[1] - 0.42) * 0.72), (a[0] * 0.95, 0.66)], x, y, s), color="ink", width=width)
    if not bare:
        for a, b, r in ((-0.33, 0.74, 0.16), (0.34, 0.73, 0.16), (-0.12, 0.88, 0.17), (0.13, 0.88, 0.17)):
            c.polygon(at(oval(a, b, r, r * 0.62, n=26), x, y, s), fill=CROWN, color="ink", width=width * 0.8)


def fence(c, x0, x1, y, high, width=1.2):
    """A wire fence between x0 and x1: posts and wires that run past them."""
    for u in np.linspace(x0 + 0.04, x1 - 0.04, 3):
        c.segment((u, y), (u, y + high), color="ink", width=width)
    for v in (0.25, 0.48, 0.71, 0.94):
        c.segment((x0, y + v * high), (x1, y + v * high), color="ink", width=width * 0.45)


def window(c, x, y, r, fill="white", width=1.0):
    c.circle((x, y), r, fill=fill, color="ink", width=width, n=60)


def heather(c, x0, x1, y, seed=1, gap=0.075, high=0.10):
    """A row of small heather sprigs."""
    g = np.random.default_rng(seed)
    for x in np.arange(x0, x1, gap):
        h = high * g.uniform(0.7, 1.1)
        for a in (-0.35, 0.0, 0.35):
            c.segment((x, y), (x + a * h, y + h), color=tint("plastid", 0.25), width=0.7)
