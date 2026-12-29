"""Helpers shared by the figures of F6, Chapter 3, "Choices and loops". One unit of a drawing is one inch on the page.

A bean is a kidney with a pale scar on its inner side, and a heavier bean is a larger one. A value in memory is a box with
its name above it. DNA is a row of letters from 5' to 3'. The four letters have the series colours only in the two figures
without a bean, because the library does not mix the accent and the series.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh
from bhb.figlib.tikz import FILL

GLASS = tint("ink", 0.93)
CASE = tint("ink", 0.72)
DARK = tint("ink", 0.25)
SOIL = tint("membrane", 0.55)
BEAN = tint("accent", 0.42)
PEA = tint("wall", 0.45)
CLAY = tint("accent", 0.80)
LETTER = {"A": "series1", "C": "series2", "G": "series3", "T": "series4"}
KIDNEY = [(-0.50, 0.02), (-0.42, 0.24), (-0.18, 0.33), (0.10, 0.34), (0.38, 0.27), (0.50, 0.04), (0.44, -0.18), (0.27, -0.27), (0.10, -0.20), (-0.06, -0.17), (-0.22, -0.23), (-0.40, -0.21)]


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def code(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\texttt{" + words + "}", pos=pos, color=color)


def put(x, y, s=1.0, angle=0.0, sx=1.0, sy=1.0):
    """The place of a drawing. sx and sy are the units of the canvas in one inch, for a canvas with axes."""
    return lambda pts: sh.place(np.asarray(pts, float), (0, 0), angle, s) * (sx, sy) + (x, y)


def lead(c, *pts):
    c.path(list(pts), color="muted", width=0.6)


def bean(c, x, y, s, angle=0.0, k=1.0, fill=BEAN, dry=False, hole=False, sx=1.0, sy=1.0):
    """A bean of length s with its centre at (x, y). dry gives it wrinkles, hole the mark of a beetle."""
    q = put(x, y, s, angle, sx, sy)
    out = sh.spline(KIDNEY, 8, closed=True)
    if dry:
        out = out * (1, 0.9) + sh.normals(out, closed=True) * (0.016 * np.sin(np.linspace(0, 26 * np.pi, len(out))))[:, None]
    c.polygon(q(out), fill=fill, color="ink", width=0.9 * k)
    c.path(q([(-0.33, 0.13), (-0.20, 0.22), (-0.02, 0.24)]), color="white", width=1.5 * k, smooth=True)
    c.polygon(q(sh.blob(0.075, 0.030, 0.0, n=20) + (0.03, -0.150)), fill="white", color="ink", width=0.5 * k)
    if dry:
        for pts in ([(-0.28, 0.03), (-0.14, 0.07), (0.0, 0.02)], [(0.10, 0.14), (0.24, 0.10), (0.36, 0.14)], [(0.14, -0.02), (0.26, -0.06), (0.38, -0.02)]):
            c.path(q(pts), color="ink", width=0.5 * k, smooth=True)
    if hole:
        c.polygon(q(sh.blob(0.07, 0.06, 0.0, n=20) + (0.22, 0.08)), fill="ink", color="ink", width=0.4 * k)


def pea(c, x, y, r, wrinkled=False, seed=0, k=1.0):
    """A pea of radius r, smooth or with folds in its coat."""
    if wrinkled:
        q = put(x, y, r, 40 * seed)
        out = sh.blob(0.95, 0.90, 0.11, sh.rng("pea", seed + 3), n=60, modes=(3, 8))
        c.polygon(q(out), fill=PEA, color="ink", width=0.8 * k)
        for pts in ([(-0.65, 0.15), (-0.35, 0.32), (-0.05, 0.12), (0.2, 0.30)], [(-0.45, -0.30), (-0.10, -0.18), (0.15, -0.42)], [(0.30, -0.05), (0.50, 0.15), (0.70, -0.02)]):
            c.path(q(pts), color="ink", width=0.55 * k, smooth=True)
    else:
        c.circle((x, y), r, n=48, fill=PEA, color="ink", width=0.8 * k)
        t = np.linspace(1.85, 2.75, 10)
        c.path(np.stack([x + 0.66 * r * np.cos(t), y + 0.66 * r * np.sin(t)], axis=1), color="white", width=1.3 * k)


def bowl(c, x, y, wide, tall, k=1.0, fill=GLASS):
    """The front of a bowl; (x, y) is the middle of its rim. Draw what lies in it before."""
    t = np.linspace(np.pi, 2 * np.pi, 40)
    pts = np.stack([x + wide / 2 * np.cos(t), y + tall * np.sin(t)], axis=1)
    c.polygon(pts, fill=fill, color="ink", width=1.0 * k)
    c.segment((x - 0.20 * wide, y - tall - 0.01), (x + 0.20 * wide, y - tall - 0.01), color="ink", width=2.2 * k)


def pot(c, x, y, wide, tall, k=1.0):
    """A pot of clay with soil; (x, y) is the middle of its foot. Gives back the height of the soil."""
    a, b = wide / 2, 0.36 * wide
    c.polygon([(x - b, y), (x + b, y), (x + a, y + tall), (x - a, y + tall)], fill=CLAY, color="ink", width=1.0 * k)
    c.polygon([(x - 0.90 * a, y + 0.86 * tall), (x + 0.90 * a, y + 0.86 * tall), (x + 0.78 * a, y + 0.22 * tall), (x - 0.78 * a, y + 0.22 * tall)], fill=SOIL, color=None)
    return y + 0.86 * tall


def box(c, x, y, wide, tall, value="", name="", fill="white", k=1.0, color="ink", dash="solid"):
    """A value in memory: a box with its name above; (x, y) is the middle of the box."""
    c.polygon([(x - wide / 2, y - tall / 2), (x + wide / 2, y - tall / 2), (x + wide / 2, y + tall / 2), (x - wide / 2, y + tall / 2)], fill=fill, color=color, width=1.1 * k, dash=dash)
    if value:
        code(c, x, y, value)
    if name:
        code(c, x, y + tall / 2 + 0.11, name)


def strand(c, x, y, letters, size, colours=True, ends=True):
    """A strand of DNA as a row of letter boxes; (x, y) is the lower left corner. Gives back the middles of the boxes."""
    xs = [x + (i + 0.5) * size for i in range(len(letters))]
    c.segment((x - 0.10, y + size / 2), (x + len(letters) * size + 0.10, y + size / 2), color="ink", width=1.6, layer=FILL)
    for v, l in zip(xs, letters):
        c.polygon([(v - size / 2, y), (v + size / 2, y), (v + size / 2, y + size), (v - size / 2, y + size)], fill=tint(LETTER[l], 0.75) if colours else "white", color="ink", width=0.8)
        code(c, v, y + size / 2, l)
    if ends:
        say(c, x - 0.12, y + size / 2, "5'", pos="left")
        say(c, x + len(letters) * size + 0.12, y + size / 2, "3'", pos="right")
    return xs


def drawer(c, x, y, wide, tall, k=1.0, count=26, seed=1):
    """An open drawer seen from the front and above, with beans; (x, y) is its lower left corner."""
    d = 0.42 * tall
    c.polygon([(x, y + d), (x + wide, y + d), (x + 0.90 * wide, y + tall), (x + 0.10 * wide, y + tall)], fill=tint("membrane", 0.86), color="ink", width=1.0 * k)
    rs = sh.rng("drawer", seed)
    spots = []
    for v in rs.uniform((0.16, 0.54), (0.84, 0.86), (900, 2)):
        if len(spots) < count and all(np.hypot((v[0] - p[0]) * wide, (v[1] - p[1]) * tall) > 0.14 * k for p in spots):
            spots.append(v)
    for v in sorted(spots, key=lambda p: -p[1]):
        bean(c, x + v[0] * wide, y + v[1] * tall, (0.15 + 0.05 * rs.rand()) * k, rs.uniform(-60, 60), k=0.6 * k)
    c.polygon([(x - 0.03, y), (x + wide + 0.03, y), (x + wide + 0.03, y + d), (x - 0.03, y + d)], fill=tint("membrane", 0.62), color="ink", width=1.1 * k)
    c.circle((x + wide / 2, y + d / 2), 0.035 * k, fill=DARK, color="ink", width=0.6 * k)


def question(c, x, y, wide, tall, words, k=1.0):
    """A question in a frame with six sides."""
    a, b, e = wide / 2, tall / 2, 0.16
    c.polygon([(x - a, y), (x - a + e, y + b), (x + a - e, y + b), (x + a, y), (x + a - e, y - b), (x - a + e, y - b)], fill=GLASS, color="ink", width=1.1 * k)
    say(c, x, y, words)


def bent(c, *pts, color="ink", width=1.2, **kw):
    """A smooth arrow through the points."""
    c.path(sh.spline(list(pts), 14), color=color, width=width, arrow="->", **kw)
