"""Helpers shared by the figures of L1, Chapter 12, "After the fire".

A drawing is made in inches. Living plants are green, dead wood is black or grey, soil is brown and lava is dark grey in
each figure of the chapter. A dashed arrow with a sign is an influence."""

import csv
import math
import os

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", CODE)

LINE = 0.165                       # the distance of two lines of a label, in inches
GREEN = "plastid"
DARK = tint("plastid", 0.20)       # needles of pine and spruce
MID = tint("plastid", 0.45)        # leaves of shrubs and grass
PALE = tint("plastid", 0.70)       # low mats and cushions
SOIL = tint("membrane", 0.35)
WOOD = tint("membrane", 0.20)
ASH = tint("muted", 0.78)
BURNT = tint("ink", 0.15)
LAVA = tint("ink", 0.40)
STONE = tint("muted", 0.60)
ICE = tint("water", 0.82)
SEA = tint("water", 0.65)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), "\\strut " + words, pos=pos, color=color, **kw)


def lines(c, x, y, words, step=LINE, **kw):
    """The lines of a label under each other, the first at the height y."""
    for k, one in enumerate(words):
        c.text((x, y - step * k), "\\strut " + one, **kw)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def oval(x, y, a, b=0.0, n=40):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def at(pts, x, y, s=1.0, angle=0.0, mirror=False):
    return sh.place(np.asarray(pts, float), (x, y), angle, s, mirror)


def lump(x, y, a, b, key, rough=0.10, n=40):
    """An uneven oval, the same in each run."""
    g = sh.rng("lump", key)
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    r = 1 + sum(rough / k * math.cos(g.uniform(0, 6.28)) * np.cos(k * t + g.uniform(0, 6.28)) for k in (2, 3, 5))
    return np.stack([x + a * r * np.cos(t), y + b * r * np.sin(t)], axis=1)


def frame(c, xr, yr, yname="", xname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0, over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    f = ph.Frame(c, xr, yr)
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels, grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")
    return f


def rows(data_set, table):
    """The rows of a table of a data set of this volume."""
    with open(os.path.join(DATA, data_set, "extract", table + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------ ground
def ground(c, x0, x1, y, fill, deep=0.12, key="g", rough=0.012, width=0.9):
    """A strip of ground with an uneven surface at the height y."""
    g = sh.rng("ground", key)
    xs = np.linspace(x0, x1, max(4, int((x1 - x0) / 0.12)))
    top = [(x, y + g.uniform(-rough, rough)) for x in xs]
    c.polygon([(x0, y - deep), *top, (x1, y - deep)], fill=fill, color=None)
    c.path(top, color="ink", width=width)


def pebbles(c, x0, x1, y0, y1, n, key, r=0.022, fill=STONE):
    g = sh.rng("pebbles", key)
    for k in range(n):
        x, y, s = g.uniform(x0, x1), g.uniform(y0, y1), r * g.uniform(0.6, 1.3)
        c.polygon(lump(x, y, s * 1.3, s, f"{key}{k}", n=10), fill=fill, color="ink", width=0.4)


# ------------------------------------------------------------------------------------------------ trees
def pine(c, x, y, high, half=0.0, fill=DARK, width=0.6, key=0, bare=0.34):
    """A lodgepole pine: a straight trunk and a narrow crown of tufts; (x, y) is on the ground."""
    half = half or 0.13 * high
    t = 0.022 * high ** 0.7 + 0.006
    c.polygon([(x - t, y), (x + t, y), (x + 0.4 * t, y + 0.9 * high), (x - 0.4 * t, y + 0.9 * high)], fill=WOOD, color="ink", width=width)
    n = 5
    for k in range(n):
        q = k / (n - 1)
        h = y + high * (bare + (0.90 - bare) * q)
        a = half * (1.0 - 0.62 * q)
        c.polygon(lump(x + 0.10 * half * (-1) ** k, h, a, 0.115 * high * (1 - 0.25 * q), f"p{key}{k}", rough=0.16), fill=fill, color="ink", width=width)


def snag(c, x, y, high, fill=BURNT, lean=0.0, width=0.6, key=0, twigs=5):
    """A dead trunk with a few short dead branches."""
    g = sh.rng("snag", key)
    t = 0.030 * high ** 0.7 + 0.004
    for k in range(twigs):
        h, m = high * (0.42 + 0.50 * k / max(1, twigs - 1)), (-1) ** k
        z = g.uniform(0.07, 0.13) * high * (1.15 - 0.6 * h / high)
        a = (x + lean * h / high, y + h)
        c.segment(a, (a[0] + m * z, a[1] - 0.25 * z), color=fill, width=1.1)
    c.polygon([(x - t, y), (x + t, y), (x + lean + 0.3 * t, y + high), (x + lean - 0.3 * t, y + high)], fill=fill, color="ink", width=width)


def seedling(c, x, y, s, width=0.8):
    """A very young pine: a stem with a tuft of needles; s is its height."""
    c.segment((x, y), (x, y + 0.55 * s), color=GREEN, width=width)
    for a in (35, 62, 90, 118, 145):
        r = math.radians(a)
        c.segment((x, y + 0.45 * s), (x + 0.55 * s * math.cos(r), y + 0.45 * s + 0.55 * s * math.sin(r)), color=GREEN, width=width)


def spruce(c, x, y, high, half=0.0, fill=DARK, width=0.6, n=4):
    """A spruce with a pointed crown in layers; (x, y) is on the ground."""
    half = half or 0.24 * high
    c.polygon([(x - 0.03 * high, y), (x + 0.03 * high, y), (x + 0.03 * high, y + 0.2 * high), (x - 0.03 * high, y + 0.2 * high)], fill=WOOD, color="ink", width=width)
    h = 0.86 * high / n
    for k in range(n - 1, -1, -1):
        top = y + 0.14 * high + (n - k) * h
        wt, wb = half * (0.0 if k == 0 else 0.45 * k / n), half * (k + 1.0) / n
        c.polygon([(x - wt, top), (x + wt, top), (x + wb, top - 1.15 * h), (x + 0.4 * wb, top - 0.98 * h), (x - 0.4 * wb, top - 1.08 * h), (x - wb, top - 1.15 * h)],
                  fill=fill, color="ink", width=width)


def bush(c, x, y, half, high, fill=MID, width=0.6, key=0):
    """A rounded shrub with several stems."""
    for u in (-0.35, 0.0, 0.35):
        c.segment((x + 0.4 * u * half, y), (x + u * half * 1.2, y + 0.5 * high), color="ink", width=1.0)
    for u, v, a in ((-0.48, 0.52, 0.50), (0.48, 0.50, 0.50), (0.0, 0.66, 0.56)):
        c.polygon(lump(x + u * half, y + v * high, a * half, 0.36 * high, f"b{key}{u}", rough=0.14), fill=fill, color="ink", width=width)


def broadleaf(c, x, y, high, half=0.0, fill=MID, width=0.6, key=0):
    """A tree with one trunk and a round crown."""
    half = half or 0.30 * high
    c.polygon([(x - 0.035 * high, y), (x + 0.035 * high, y), (x + 0.02 * high, y + 0.6 * high), (x - 0.02 * high, y + 0.6 * high)], fill=WOOD, color="ink", width=width)
    c.polygon(lump(x, y + 0.66 * high, half, 0.34 * high, f"t{key}", rough=0.16), fill=fill, color="ink", width=width)


def cushion(c, x, y, half, high, fill=PALE, width=0.7, key=0):
    """A low cushion plant with a flat base."""
    g = sh.rng("cushion", key)
    top = [(x + half * math.cos(t), y + high * math.sin(t) * g.uniform(0.92, 1.05)) for t in np.linspace(0, math.pi, 13)]
    c.polygon(top, fill=fill, color="ink", width=width)
    for u in (-0.5, 0.0, 0.5):
        c.segment((x + u * half, y + 0.25 * high), (x + 1.15 * u * half, y + 0.62 * high), color=GREEN, width=0.8)


def tuft(c, x, y, s, n=5, width=0.9):
    """A tuft of grass, s high."""
    for k in range(n):
        u = (k - (n - 1) / 2) / n
        c.spline([(x + 0.12 * u * s, y), (x + 0.35 * u * s, y + 0.6 * s), (x + 1.1 * u * s, y + s * (1 - 0.35 * abs(u)))], color=GREEN, width=width)


# ------------------------------------------------------------------------------------------------ cone, seed, flame
def cone(c, x, y, s, opened=False, width=0.7):
    """A cone that hangs from its stalk; (x, y) is its middle and s its length."""
    c.segment((x, y + 0.45 * s), (x, y + 0.72 * s), color="ink", width=2.0)
    if not opened:
        egg = [(x + s * 0.30 * math.cos(t) * (1 + 0.12 * math.sin(t)), y + s * 0.50 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
        c.polygon(egg, fill=SOIL, color="ink", width=width)
        for k in range(-2, 3):
            h = 0.17 * k
            half = 0.30 * math.sqrt(max(0.0, 1 - (h / 0.5) ** 2))
            c.spline([(x - half * s, y + h * s), (x - 0.5 * half * s, y + (h - 0.07) * s), (x, y + (h - 0.02) * s), (x + 0.5 * half * s, y + (h - 0.07) * s), (x + half * s, y + h * s)], color="ink", width=width)
        return
    for k in range(5):
        h = 0.36 - 0.18 * k
        half = (0.26, 0.38, 0.42, 0.36, 0.24)[k]
        for m in (-1, 1):
            c.polygon([(x, y + (h + 0.08) * s), (x + m * half * s, y + (h - 0.10) * s), (x + m * (half - 0.07) * s, y + (h - 0.19) * s), (x, y + (h - 0.08) * s)], fill=SOIL, color="ink", width=width)
    c.polygon([(x - 0.05 * s, y - 0.48 * s), (x + 0.05 * s, y - 0.48 * s), (x + 0.05 * s, y + 0.46 * s), (x - 0.05 * s, y + 0.46 * s)], fill=WOOD, color="ink", width=0.5)


def seed(c, x, y, s, angle=0.0, width=0.5):
    """A seed with one wing."""
    c.polygon(at([(0, 0.10), (0.35, 0.28), (0.80, 0.20), (1.0, 0.0), (0.75, -0.12), (0.30, -0.10), (0, -0.08)], x, y, s, angle), fill=tint("membrane", 0.75), color="ink", width=width)
    c.polygon(at(oval(-0.05, 0.0, 0.17, 0.12, n=16), x, y, s, angle), fill="ink", color=None)


def flame(c, x, y, s, width=0.7):
    """A flame, s high; (x, y) is the middle of its base."""
    out = [(0, 0), (-0.26, 0.08), (-0.36, 0.30), (-0.24, 0.52), (-0.20, 0.36), (-0.06, 0.62), (0.02, 1.0), (0.16, 0.66), (0.20, 0.44), (0.30, 0.56), (0.35, 0.30), (0.24, 0.07)]
    c.spline(at(out, x, y, s), closed=True, fill=tint("accent", 0.25), color="ink", width=width)
    c.spline(at([(0, 0.05), (-0.14, 0.18), (-0.04, 0.34), (0.02, 0.52), (0.12, 0.30), (0.13, 0.14)], x, y, s), closed=True, fill=tint("accent", 0.80), color=None)


# ------------------------------------------------------------------------------------------------ gull and stone
def gull(c, x, y, s, mirror=False, width=0.7, sits=False):
    """A gull with white body and grey wing, looking to the right; (x, y) is under it, s is its length."""
    def p(pts):
        return at(pts, x, y, s, 0.0, mirror)
    if not sits:
        for u in (-0.02, 0.06):
            c.segment(*p([(u, 0.16), (u, 0.0)]), color="ink", width=width)
    c.spline(p([(0.40, 0.52), (0.30, 0.58), (0.20, 0.50), (0.14, 0.38), (-0.20, 0.32), (-0.52, 0.24), (-0.22, 0.14), (0.05, 0.11), (0.22, 0.18), (0.32, 0.36)]), closed=True, fill="white", color="ink", width=width)
    c.polygon(p([(0.10, 0.36), (-0.22, 0.31), (-0.58, 0.22), (-0.20, 0.17), (0.06, 0.20)]), fill=tint("ink", 0.62), color="ink", width=width)
    c.polygon(p([(0.38, 0.54), (0.54, 0.47), (0.38, 0.45)]), fill="ink", color=None)
    c.circle(p([(0.31, 0.505)])[0], 0.022 * s, fill="ink", color=None, n=12)


def boulder(c, x, y, half, high, fill=STONE, width=0.9, key=0):
    """A round boulder that rests at (x, y)."""
    c.polygon(lump(x, y + high / 2, half, high / 2, f"s{key}", rough=0.07), fill=fill, color="ink", width=width)


def sign(c, x, y, words, r=0.095):
    """Plus, minus or zero in a small white disc."""
    c.circle((x, y), r, fill="white", color="ink", width=0.7)
    if words == "0":
        c.polygon(oval(x, y, 0.36 * r, 0.56 * r), color="ink", width=1.0)
        return
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="ink", width=1.2)
    if words == "+":
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color="ink", width=1.2)
