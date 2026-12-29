"""Helpers shared by the figures of B1, Chapter 1, "Seeing microbes"."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

GREY = tint("ink", 0.42)
MID = tint("ink", 0.60)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)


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


def oval(x, y, a, b=0.0, n=48, angle=0.0):
    return sh.place(sh.blob(a, b or a, rough=0, n=n), (x, y), angle)


def rod(x, y, long, wide, angle=0.0, pinch=0.0, n=20):
    """The outline of a rod with round ends, `long` from tip to tip. pinch narrows its middle, as before a division."""
    r = wide / 2
    t = np.linspace(-math.pi / 2, math.pi / 2, n)
    a = long / 2 - r
    right = np.stack([a + r * np.cos(t), r * np.sin(t)], axis=1)
    u = np.linspace(a, -a, 41)[1:-1]
    top = np.stack([u, r * (1 - pinch * np.exp(-((u / (0.34 * wide + 1e-9)) ** 2)))], axis=1)
    left = -right
    low = -top
    return sh.place(np.vstack([right, top, left, low]), (x, y), angle)


def bar(c, x, y, long, words, up=True, pos=None, gap=0.02):
    """A scale bar that starts at (x, y)."""
    c.path([(x, y), (x + long, y)], color="ink", width=1.8)
    say(c, x + long / 2, y + (gap if up else -gap), words, pos=pos or ("above" if up else "below"))


def slipper(x, y, long, wide, angle=0.0, n=60):
    """The outline of Paramecium: blunt in front (right), widest behind the middle, pointed at the rear, and the course of its groove."""
    t = np.linspace(0, 1, n)
    half = np.sin(math.pi * t ** 0.86) ** 0.62 * (0.82 + 0.30 * np.exp(-(((t - 0.40) / 0.26) ** 2)))
    half = half / half.max() * wide / 2
    s = (t - 0.5) * long
    out = np.vstack([np.stack([s, half], axis=1), np.stack([s, -half], axis=1)[::-1][1:-1]])
    groove = np.array([(0.42, 0.16), (0.25, 0.02), (0.05, -0.16), (-0.05, -0.12)]) * (long, wide)
    return sh.place(out, (x, y), angle), sh.place(groove, (x, y), angle)


def hairs(c, outline, long, every=1, color="ink", width=0.5, bend=0.3):
    """Short hairs that stand on an outline."""
    nr = sh.normals(outline, True)
    mid = outline.mean(axis=0)
    if np.mean(np.sum(nr * (outline - mid), axis=1)) < 0:
        nr = -nr
    tg = np.stack([-nr[:, 1], nr[:, 0]], axis=1)
    for p, q, t in zip(outline[::every], nr[::every], tg[::every], strict=True):
        c.path([p, p + long * (q + bend * t)], color=color, width=width)


def ribosome(c, x, y, s, angle=0.0, fill=GREY, edge="ink", width=0.8):
    """A ribosome, s from the top of its small part to the bottom of its large part."""
    big = sh.place(sh.spline([(-0.50, -0.05), (-0.42, 0.10), (-0.12, 0.06), (0.05, 0.12), (0.30, 0.05), (0.50, 0.0), (0.44, -0.30), (0.18, -0.52), (-0.16, -0.53), (-0.42, -0.34)], 8, closed=True), (x, y), angle, s)
    small = sh.place(sh.spline([(-0.42, 0.14), (-0.44, 0.27), (-0.22, 0.34), (-0.05, 0.47), (0.20, 0.45), (0.30, 0.30), (0.40, 0.20), (0.28, 0.09), (0.02, 0.15), (-0.18, 0.10)], 8, closed=True), (x, y), angle, s)
    c.polygon(big, fill=fill, color=edge, width=width)
    c.polygon(small, fill=PALE, color=edge, width=width)


def salt(c, x, y, s, angle=0.0, width=1.0):
    """A grain of salt: a cube that has worn corners, seen a little from above. s is the width of its front."""
    f = lambda pts: sh.place(np.array(pts) * s, (x, y), angle)      # noqa: E731
    c.polygon(f([(-0.5, -0.5), (0.36, -0.5), (0.36, 0.30), (-0.5, 0.30)]), fill="white", color="ink", width=width)
    c.polygon(f([(-0.5, 0.30), (0.36, 0.30), (0.5, 0.5), (-0.33, 0.5)]), fill=FAINT, color="ink", width=width)
    c.polygon(f([(0.36, -0.5), (0.5, -0.30), (0.5, 0.5), (0.36, 0.30)]), fill=PALE, color="ink", width=width)


def field(c, x, y, r, fill="white", width=1.0):
    """The round field of a microscope."""
    c.circle((x, y), r, fill=fill, color="ink", width=width)
