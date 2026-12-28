"""Helpers shared by the figures of A1, Chapter 7, "Snails, clams and squid". One unit of a drawing is one inch on the page.

The cut animals have the same colours in each figure: mantle and skin blue and plain, foot and muscle brown with dots, gut
green with small cells, shell dark grey, mantle cavity white. The values are those of the layers of Volume A1."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
OUTER = tint("series1", 0.55)
MIDDLE = tint("series2", 0.55)
INNER = tint("series3", 0.55)
JELLY = tint("muted", 0.82)
SHELL = tint("ink", 0.35)
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
SHADE = tint("accent", 0.82)
OUT = "sims/A1/coil/out/"


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def line(c, *pts, color="ink", width=1.3, **kw):
    c.spline(list(pts), color=color, width=width, cap="round", **kw)


def lead(c, a, b):
    """A thin line from a label to its part, with a dot at the part."""
    c.segment(a, b, color="ink", width=0.5)
    c.circle(b, 0.016, fill="ink", color=None)


def oval(x, y, a, b=0.0, n=48, angle=0.0, power=2.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n, power=power), (x, y), angle, 1.0)


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing at (x, y) with the scale s. Angles are in degrees."""
    return lambda pts: sh.place(np.asarray(pts, float), (x, y), angle, s, flip)


def smooth(pts, n=10, closed=True):
    return sh.spline(np.asarray(pts, float), n, closed)


def shrink(pts, d):
    """The outline moved inwards by d, for both directions of travel."""
    p = np.asarray(pts, float)
    a = sh.offset(p, d)
    b = sh.offset(p, -d)
    return a if np.ptp(a[:, 0]) + np.ptp(a[:, 1]) < np.ptp(b[:, 0]) + np.ptp(b[:, 1]) else b


def dots(outline, step=0.07, margin=0.02, seed="dots", holes=()):
    p = np.asarray(outline, float)
    rs = sh.rng("a1-07", seed)
    x0, y0 = p.min(axis=0)
    x1, y1 = p.max(axis=0)
    g = np.array([(x + (step / 2 if j % 2 else 0), y) for j, y in enumerate(np.arange(y0, y1 + step, step * 0.87)) for x in np.arange(x0, x1 + step, step)])
    g = g + rs.uniform(-0.16, 0.16, g.shape) * step
    keep = sh.inside(shrink(p, margin), g)
    for h in holes:
        keep &= ~sh.inside(shrink(h, -margin), g)
    return g[keep]


# ------------------------------------------------------------------------------------------------ parts of a cut mollusc
def muscle(c, pts, step=0.07, size=0.02, width=0.6, seed="foot"):
    c.polygon(pts, fill=MIDDLE, color="ink", width=width)
    d = dots(pts, step, seed=seed)
    if len(d):
        c.stipple(d, size, color="series2", layer=2)


def mantle(c, pts, width=0.6):
    c.polygon(pts, fill=OUTER, color="ink", width=width)


def shell(c, pts, width=0.6):
    c.polygon(pts, fill=SHELL, color="ink", width=width)


def gut(c, pts, wide, n=60, width=0.5):
    p = sh.resample(sh.spline(np.asarray(pts, float), 12), n)
    c.polygon(sh.tube(p, wide), fill=INNER, color="ink", width=width)
    nr = sh.normals(p)
    for k in range(3, n - 1, 4):
        c.segment(p[k] + nr[k] * wide / 2, p[k] - nr[k] * wide / 2, color="series3", width=0.4)


def band(pts, wide, n=60):
    return sh.tube(sh.resample(sh.spline(np.asarray(pts, float), 12), n), wide)


def comb(c, pts, long, n=9, color="series1", width=0.9):
    """A gill: a stem with side threads."""
    p = sh.resample(sh.spline(np.asarray(pts, float), 12), n + 1)
    nr = sh.normals(p)
    c.path(p, color=color, width=width + 0.4)
    for k in range(1, n + 1):
        c.segment(p[k] + nr[k] * long / 2, p[k] - nr[k] * long / 2, color=color, width=width)


def rasp(c, pts, n=6, long=0.05, width=0.8):
    """The radula: a short ribbon with teeth."""
    p = sh.resample(sh.spline(np.asarray(pts, float), 12), n + 1)
    nr = sh.normals(p)
    c.path(p, color="ink", width=width + 0.5)
    for k in range(n + 1):
        c.segment(p[k], p[k] + nr[k] * long, color="ink", width=width)


# ------------------------------------------------------------------------------------------------ the cut animals, head to the left
def plan(c, x, y, s):
    """The common plan, 2 units long: cap shell, mantle, mantle cavity at the rear, foot, gut, radula."""
    q = put(x, y, s)
    c.polygon(q(smooth([(-0.62, 0.0), (-0.70, 0.22), (-0.45, 0.50), (0.0, 0.63), (0.38, 0.52), (0.52, 0.26), (0.50, 0.0), (0, -0.04)])), fill=PALE, color="ink", width=0.5)
    mantle(c, q(smooth([(-0.62, 0.02), (-0.80, 0.18), (-1.02, 0.14), (-1.10, -0.02), (-1.02, -0.16), (-0.80, -0.14), (-0.62, -0.10)])))
    muscle(c, q(smooth([(-0.80, -0.03), (-0.86, -0.22), (-0.95, -0.36), (-0.5, -0.385), (0.4, -0.385), (0.98, -0.36), (0.80, -0.20), (0.58, -0.04), (0.0, 0.01)])), step=0.075 * s)
    gut(c, q([(-1.10, -0.06), (-0.80, 0.02), (-0.50, 0.12), (-0.28, 0.36), (0.02, 0.26), (0.10, 0.12), (0.30, 0.18), (0.44, 0.34), (0.66, 0.24)]), 0.10 * s)
    rasp(c, q([(-1.04, -0.10), (-0.92, -0.08), (-0.80, -0.045)]), long=0.055 * s)
    comb(c, q([(0.66, 0.36), (0.78, 0.18), (0.84, 0.00)]), 0.15 * s, n=7)
    mantle(c, q(band([(-0.86, 0.22), (-0.62, 0.50), (0.0, 0.72), (0.55, 0.58), (0.86, 0.30), (1.02, 0.04)], 0.085)))
    shell(c, q(band([(-0.95, 0.22), (-0.68, 0.57), (0.0, 0.805), (0.60, 0.655), (0.94, 0.34), (1.12, 0.03)], 0.08)))


def chiton(c, x, y, s):
    """2 units long: eight plates, broad foot, gills in a row in the groove."""
    q = put(x, y, s)
    c.polygon(q(smooth([(-0.85, -0.05), (-0.6, 0.18), (0, 0.27), (0.6, 0.18), (0.85, -0.05), (0, -0.08)])), fill=PALE, color="ink", width=0.5)
    mantle(c, q(band([(-1.02, -0.14), (-0.74, 0.14), (0.0, 0.28), (0.74, 0.14), (1.02, -0.14)], 0.10)))
    muscle(c, q(smooth([(-0.70, -0.08), (-0.78, -0.24), (0, -0.265), (0.86, -0.24), (0.80, -0.08), (0, -0.05)])), step=0.06 * s * 1.3)
    gut(c, q([(-0.86, -0.13), (-0.70, 0.02), (-0.30, 0.12), (0.10, 0.04), (0.45, 0.10), (0.86, -0.06)]), 0.09 * s)
    rasp(c, q([(-0.86, -0.18), (-0.74, -0.10), (-0.62, -0.05)]), n=5, long=0.06 * s, width=0.6)
    top = sh.resample(sh.spline(np.array([(-0.98, -0.04), (-0.72, 0.24), (0.0, 0.385), (0.72, 0.24), (0.98, -0.04)]), 14), 81)
    for k in range(8):
        a, b = 1 + 10 * k, 1 + 10 * k + 8
        shell(c, q(sh.tube(top[a:b + 1], 0.085)), width=0.5)


def clam(c, x, y, s):
    """2 units long, one valve taken away: foot below, gill, siphons at the rear (right), no head."""
    q = put(x, y, s)
    out = smooth([(-0.92, 0.0), (-0.72, 0.42), (-0.22, 0.66), (0.30, 0.58), (0.78, 0.30), (0.95, -0.05), (0.72, -0.42), (0.15, -0.60), (-0.45, -0.52), (-0.82, -0.28)])
    for a, b in (((0.72, 0.10), (1.24, 0.22)), ((0.74, -0.08), (1.26, -0.06))):
        c.polygon(q(sh.tube(np.array([a, b]), 0.15)), fill=OUTER, color="ink", width=0.6)
    shell(c, q(out))
    mantle(c, q(shrink(out, 0.08)))
    inner = shrink(out, 0.17)
    c.polygon(q(inner), fill="white", color="ink", width=0.4)
    muscle(c, q(smooth([(-0.42, 0.16), (-0.56, -0.18), (-0.80, -0.50), (-1.02, -0.74), (-0.66, -0.76), (-0.34, -0.52), (-0.05, -0.26), (0.14, 0.12), (-0.10, 0.34), (-0.34, 0.30)])), step=0.075 * s, seed="clamfoot")
    c.polygon(q(smooth([(-0.10, 0.02), (0.34, 0.16), (0.62, 0.02), (0.52, -0.24), (0.18, -0.38), (-0.12, -0.22)])), fill="white", color="series1", width=0.8)
    for k in range(9):
        t = k / 8
        c.path(q([(-0.04 + 0.60 * t, 0.03 + 0.10 * math.sin(math.pi * t)), (-0.03 + 0.52 * t, -0.20 - 0.15 * math.sin(math.pi * t))]), color="series1", width=0.8)
    gut(c, q([(-0.58, 0.22), (-0.38, 0.24), (-0.20, 0.10), (-0.10, 0.28), (0.12, 0.42), (0.40, 0.36), (0.60, 0.20)]), 0.09 * s)


def snailcut(c, x, y, s):
    """2 units long: foot flat below, coiled shell above, gut bent so that it ends above the head."""
    q = put(x, y, s)
    muscle(c, q(smooth([(-0.98, -0.40), (-0.90, -0.22), (-0.56, -0.16), (0.1, -0.16), (0.60, -0.28), (1.05, -0.44), (0.0, -0.46)])), step=0.075 * s)
    for a, b in (((-0.86, 0.02), (-1.02, 0.26)), ((-0.76, 0.05), (-0.82, 0.32))):
        c.segment(*q([a, b]), color="ink", width=2.0)
        c.circle(q([b])[0], 0.028 * s, fill="ink", color=None)
    mantle(c, q(smooth([(-0.60, -0.18), (-0.98, -0.22), (-1.02, -0.06), (-0.88, 0.08), (-0.66, 0.08), (-0.50, 0.06)])))
    cx, cy = 0.14, 0.24
    t = np.linspace(0, 2.7 * 2 * math.pi, 170)
    rr = 0.60 * np.exp(-0.115 * t)
    a0 = math.radians(205)
    coil = np.stack([cx + rr * np.cos(a0 - t), cy + rr * np.sin(a0 - t)], axis=1)
    c.polygon(q(np.vstack([coil[:63]])), fill=PALE, color=None)
    c.polygon(q(sh.tube(coil, 0.075 * np.exp(-0.06 * t))), fill=SHELL, color="ink", width=0.4)
    mantle(c, q(band([(-0.36, 0.06), (-0.43, -0.03), (-0.38, -0.13), (-0.24, -0.17)], 0.08, 20)))
    gut(c, q([(-1.00, -0.13), (-0.75, -0.08), (-0.35, -0.10), (0.05, -0.12), (0.36, 0.00), (0.46, 0.26), (0.28, 0.52), (0.00, 0.52), (-0.16, 0.30), (-0.32, 0.13), (-0.52, 0.17)]), 0.085 * s, n=80)
    rasp(c, q([(-0.98, -0.18), (-0.86, -0.15), (-0.74, -0.13)]), n=5, long=0.05 * s, width=0.6)


ARMS = [[(-0.62, 0.10), (-0.90, 0.17), (-1.16, 0.12)], [(-0.62, 0.05), (-0.92, 0.07), (-1.22, 0.02)], [(-0.62, 0.0), (-0.92, -0.03), (-1.20, -0.07)],
        [(-0.62, -0.05), (-0.90, -0.12), (-1.12, -0.17)]]


def squid(c, x, y, s, mantle_wide=1.0):
    """2.4 units long, cut along the middle: arms to the left, mantle to the right, pen in the back, funnel below."""
    q = put(x, y, s)
    k = mantle_wide
    for a in ARMS:
        muscle(c, q(sh.tube(sh.spline(np.array(a), 10), np.linspace(0.085, 0.015, len(sh.spline(np.array(a), 10))))), step=0.09, size=0.012, width=0.45, seed=str(a[2]))
    out = smooth([(-0.36, 0.20 * k + 0.02), (0.1, 0.25 * k), (0.65, 0.18 * k), (1.18, 0.0), (0.65, -0.18 * k), (0.1, -0.25 * k), (-0.36, -0.20 * k - 0.02)])
    c.polygon(q(smooth([(0.55, 0.12), (0.80, 0.33), (1.16, 0.08), (1.18, 0.0), (0.8, 0.05)])), fill=OUTER, color="ink", width=0.6)
    mantle(c, q(out))
    c.polygon(q(smooth([(-0.40, 0.13 * k + 0.02), (0.1, 0.165 * k), (0.60, 0.10 * k), (0.92, 0.0), (0.60, -0.10 * k), (0.1, -0.165 * k), (-0.40, -0.13 * k - 0.02)])), fill="white", color="ink", width=0.4)
    c.polygon(q(smooth([(-0.40, 0.14), (0.2, 0.15 * k), (0.66, 0.07), (0.66, 0.0), (0.2, -0.02), (-0.40, -0.04)])), fill=PALE, color="ink", width=0.4)
    muscle(c, q(smooth([(-0.18, -0.08), (-0.40, -0.10), (-0.62, -0.20), (-0.60, -0.27), (-0.36, -0.23), (-0.16, -0.17)])), step=0.06, size=0.013, width=0.5, seed="funnel")
    mantle(c, q(smooth([(-0.38, 0.15), (-0.56, 0.14), (-0.66, 0.05), (-0.64, -0.06), (-0.50, -0.10), (-0.38, -0.06)])))
    gut(c, q([(-0.66, 0.03), (-0.40, 0.05), (0.0, 0.05), (0.40, 0.07), (0.46, 0.02), (0.20, 0.0), (-0.06, -0.06)]), 0.05 * s, width=0.4)
    c.circle(q([(-0.50, 0.075)])[0], 0.045 * s, fill="white", color="ink", width=0.9)
    c.circle(q([(-0.50, 0.075)])[0], 0.022 * s, fill="ink", color=None)
    comb(c, q([(0.12, -0.09 * k), (0.36, -0.08 * k), (0.56, -0.055 * k)]), 0.055 * s, n=7, width=0.7)
    c.path(q([(-0.34, 0.20 * k), (0.1, 0.218 * k), (0.65, 0.145 * k), (1.08, 0.015)]), color="ink", width=2.2)
