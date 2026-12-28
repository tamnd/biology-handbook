"""Helpers shared by the figures of L5, Chapter 15, "Records that last". One unit of a drawing is one inch on the page.

The butterfly is drawn from above with a wing span of about one unit, the lark on its back and one unit long. `put` moves, turns and
scales them."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "L5"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
MID = tint("ink", 0.62)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.92)
PAPER = tint("membrane", 0.93)
OLD = tint("membrane", 0.80)
WOOD = tint("membrane", 0.45)
LEAF = tint("plastid", 0.45)
LIGHTLEAF = tint("plastid", 0.78)
WATER = tint("water", 0.60)
ORANGE = tint("rna", 0.15)
SHADE = tint("accent", 0.82)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def mark(c, x, y, k, r=0.095):
    """A numbered mark: a filled disc with a white number."""
    c.circle((x, y), r, color=None, fill="accent", n=30)
    c.text((x, y), r"\textbf{" + str(k) + "}", color="white")


def oval(x, y, a, b=0.0, n=40):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


def mirror(half, n=8):
    """A closed outline from its right half, given from the top to the bottom, both ends on the line x = 0."""
    p = sh.spline(half, n)
    return np.vstack([p, (p * [-1, 1])[::-1][1:-1]])


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def writing(c, x0, x1, y, rows, step=0.08, color="muted", width=0.9, last=0.6):
    """Straight strokes that stand for lines of writing."""
    for k in range(rows):
        end = x0 + (x1 - x0) * (last if k == rows - 1 else 1)
        c.segment((x0, y - step * k), (end, y - step * k), color=color, width=width)


# ------------------------------------------------------------------------------------------------ living things
FORE = closed((0.03, 0.13), (0.22, 0.30), (0.44, 0.40), (0.50, 0.37), (0.47, 0.22), (0.38, 0.06), (0.20, 0.03), (0.03, 0.04), n=8)
HIND = closed((0.03, 0.05), (0.20, 0.06), (0.36, 0.04), (0.40, -0.09), (0.31, -0.24), (0.17, -0.28), (0.07, -0.18), (0.02, -0.06), n=8)


def right_of(outline, a, b):
    """The part of a closed outline on the right of the line from a (low) to b (high)."""
    p = np.asarray(outline, float)
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    side = (p[:, 0] - a[0]) * d[1] - (p[:, 1] - a[1]) * d[0]
    out = []
    for i in range(len(p)):
        j = (i + 1) % len(p)
        if side[i] >= 0:
            out.append(p[i])
        if (side[i] >= 0) != (side[j] >= 0):
            t = side[i] / (side[i] - side[j])
            out.append(p[i] + t * (p[j] - p[i]))
    return np.array(out)


def orange_tip(c, x, y, s, angle=0.0, k=1.0, tip=ORANGE):
    """A male orange-tip from above: white wings, the outer half of the front wing orange, its corner dark, one dark dot."""
    q = put(x, y, s, angle)
    for m in (1, -1):
        f = lambda pts: q(np.asarray(pts, float) * [m, 1])
        c.polygon(f(HIND), fill="white", color="ink", width=0.8 * k)
        c.polygon(f(FORE), fill="white", color="ink", width=0.8 * k)
        c.polygon(f(right_of(FORE, (0.24, 0.0), (0.27, 0.40))), fill=tip, color="ink", width=0.5 * k)
        c.polygon(f(right_of(FORE, (0.46, 0.10), (0.385, 0.42))), fill=DARK, color=None)
        c.polygon(f(oval(0.235, 0.215, 0.016, n=14)), fill="ink", color=None)
        c.path(f([(0.015, 0.20), (0.06, 0.30), (0.11, 0.38)]), color="ink", width=0.8 * k)
        c.polygon(f(oval(0.112, 0.385, 0.014, n=12)), fill="ink", color=None)
    c.polygon(q(mirror([(0, 0.215), (0.028, 0.20), (0.03, 0.12), (0.035, 0.05), (0.022, -0.08), (0.012, -0.20), (0, -0.215)])), fill=GREY, color="ink", width=0.7 * k)


BIRD = mirror([(0, 0.475), (0.03, 0.465), (0.062, 0.43), (0.074, 0.375), (0.068, 0.315), (0.078, 0.255), (0.115, 0.17), (0.128, 0.04), (0.112, -0.10), (0.062, -0.215), (0.0, -0.25)])
WING = closed((0.082, 0.235), (0.128, 0.17), (0.150, 0.04), (0.138, -0.12), (0.080, -0.355), (0.058, -0.345), (0.085, -0.17), (0.108, -0.02), (0.104, 0.12), n=8)
TAIL = [(0.030, -0.20), (0.052, -0.485), (0.012, -0.47), (0.0, -0.45), (-0.012, -0.47), (-0.052, -0.485), (-0.030, -0.20)]


def lark(c, x, y, s, belly, throat="white", k=1.0):
    """A horned lark that lies on its back, seen from above: brown wings at the sides, a black band on the breast."""
    q = put(x, y, s)
    c.polygon(q(TAIL), fill=DARK, color="ink", width=0.8 * k)
    c.polygon(q(BIRD), fill=belly, color="ink", width=1.0 * k)
    c.polygon(q(mirror([(0, 0.43), (0.024, 0.415), (0.044, 0.35), (0.040, 0.285), (0, 0.27)])), fill=throat, color=None)
    for m in (1, -1):
        f = lambda pts: q(np.asarray(pts, float) * [m, 1])
        c.polygon(f(WING), fill=WOOD, color="ink", width=0.8 * k)
        for a in (0.3, 0.7):
            c.path(f([(0.143 - 0.03 * a, 0.04), (0.132 - 0.045 * a, -0.13), (0.078 - 0.016 * a, -0.32)]), color="ink", width=0.45 * k)
        c.polygon(f(closed((0.026, 0.435), (0.055, 0.425), (0.069, 0.375), (0.058, 0.325), (0.046, 0.375), n=6)), fill="ink", color=None)
    c.polygon(q(mirror([(0, 0.262), (0.04, 0.268), (0.072, 0.235), (0.045, 0.198), (0, 0.186)])), fill="ink", color=None)
    for i, (a, b) in enumerate([(-0.05, 0.10), (0.02, 0.12), (0.06, 0.05), (-0.02, 0.03), (-0.07, 0.0), (0.045, -0.04), (-0.035, -0.08), (0.01, -0.13)]):
        c.path(q([(a - 0.013, b + 0.012), (a, b), (a + 0.013, b + 0.012)]), color="muted" if i % 2 else "ink", width=0.45 * k)
    c.polygon(q([(-0.018, 0.462), (0.0, 0.535), (0.018, 0.462)]), fill=GREY, color="ink", width=0.6 * k)
    for m in (1, -1):
        f = lambda pts: q(np.asarray(pts, float) * [m, 1])
        c.path(f([(0.045, -0.19), (0.015, -0.26), (-0.018, -0.325)]), color="ink", width=1.3 * k)
        for a in (-0.05, -0.02, 0.012):
            c.path(f([(-0.018, -0.325), (a, -0.37)]), color="ink", width=0.7 * k)


def leafy(c, x0, x1, y0, y1, seed=1, r=0.055, k=1.0):
    """A piece of hedge: many small leaves on a dark ground."""
    rng = np.random.default_rng(seed)
    c.polygon(box(x0, y0, x1, y1), fill=tint("plastid", 0.15), color=None)
    n = int(1.5 * (x1 - x0) * (y1 - y0) / (r * r))
    for _ in range(n):
        x, y, a = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(0, np.pi)
        t = np.linspace(-1, 1, 9)
        half = 0.42 * (1 - t * t)
        p = np.vstack([np.stack([t, half], 1), np.stack([t[::-1], -half[::-1]], 1)[1:-1]]) * r
        p = p @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) + [x, y]
        c.polygon(p, fill=[LEAF, LIGHTLEAF, tint("plastid", 0.62)][rng.integers(3)], color="ink", width=0.35 * k)
