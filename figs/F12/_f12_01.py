"""Helpers shared by the figures of F12, Chapter 1, "Bread, yoghurt and pickles". One unit of a drawing is one inch on the page.

The accent marks the living workers (yeast, bacteria) in every figure; food, glass and tools are grey, and leaves are green.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "F12"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.22)
PALE = tint("muted", 0.72)
FAINT = tint("muted", 0.88)
CLEAR = tint("muted", 0.95)
SHADE = tint("accent", 0.80)
RED = tint("accent", 0.45)
CRUST = tint("membrane", 0.45)
CRUMB = tint("membrane", 0.80)
GREEN = tint("plastid", 0.45)
MID = tint("wall", 0.40)
OLIVE = tint("membrane", 0.35)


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
    c.path(list(pts), color="ink", width=0.6)


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, angle=0.0, flip=False):
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def closed(*pts, n=8):
    return sh.spline(list(pts), n, closed=True)


# ------------------------------------------------------------------------------------------------ the workers
def view(c, x, y, r, fill=CLEAR):
    """The round field of an enlarged view."""
    c.polygon(oval(x, y, r, n=90), fill=fill, color="ink", width=1.0)


def yeast(c, x, y, r, angle=40.0, bud=True, dead=False, k=1.0):
    """A yeast cell of the half length r, with a daughter in the direction of the angle."""
    fill, core = (tint("ink", 0.70), tint("ink", 0.50)) if dead else (SHADE, RED)
    if bud:
        a = np.radians(angle)
        c.polygon(oval(x + 1.28 * r * np.cos(a), y + 1.2 * r * np.sin(a), 0.48 * r), fill=fill, color="ink", width=0.8 * k)
    c.polygon(oval(x, y, r, 0.88 * r), fill=fill, color="ink", width=0.8 * k)
    c.polygon(oval(x - 0.15 * r, y - 0.05 * r, 0.32 * r), fill=core, color=None)


def rod(c, x, y, long, angle, wide=0.0, color="accent"):
    """A bacterium in the form of a rod."""
    a = np.radians(angle)
    d = np.array([np.cos(a), np.sin(a)]) * long / 2
    p = np.linspace(np.array([x, y]) - d, np.array([x, y]) + d, 6)
    c.polygon(sh.tube(p, wide or long * 0.32), fill=color, color=None)


def chain(c, x, y, n, r, angle, color="accent", bow=0.0):
    """A chain of n round bacteria."""
    a = np.radians(angle)
    for i in range(n):
        u = (i - (n - 1) / 2) * 2.05 * r
        v = bow * r * np.cos(np.pi * i / max(n - 1, 1))
        c.polygon(oval(x + u * np.cos(a) - v * np.sin(a), y + u * np.sin(a) + v * np.cos(a), r, n=20), fill=color, color="white", width=0.3)


# ------------------------------------------------------------------------------------------------ kitchen things
def bowl(c, x, y, wide, deep, k=1.0, fill=None):
    """A bowl with its rim at the height y, cut open: the content is drawn before it."""
    t = np.linspace(np.pi, 2 * np.pi, 40)
    p = np.stack([x + wide / 2 * np.cos(t), y + deep * np.sin(t)], axis=1)
    if fill:
        c.polygon(p, fill=fill, color=None)
    c.path(p, color="ink", width=1.5 * k)


def under(x, y, wide, deep, n=30):
    """The lower half of an oval, to fill a bowl up to the height y."""
    t = np.linspace(np.pi, 2 * np.pi, n)
    return np.stack([x + wide / 2 * np.cos(t), y + deep * np.sin(t)], axis=1)


def jar_line(x, y, wide, high):
    """The outline of a jar that stands on y, from the left rim round the bottom to the right rim."""
    a, n, s = wide / 2, wide * 0.36, high
    return np.array([(x - n, y + s), (x - n, y + 0.90 * s), (x - a, y + 0.78 * s), (x - a, y + 0.06 * s), (x - a + 0.05 * s, y),
                     (x + a - 0.05 * s, y), (x + a, y + 0.06 * s), (x + a, y + 0.78 * s), (x + n, y + 0.90 * s), (x + n, y + s)])


def jar(c, x, y, wide, high, level=0.72, fill=FAINT, k=1.0):
    """A jar with a content up to the share `level`."""
    a = wide / 2
    c.polygon([(x - a, y + level * high), (x - a, y + 0.06 * high), (x - a + 0.05 * high, y), (x + a - 0.05 * high, y), (x + a, y + 0.06 * high), (x + a, y + level * high)],
              fill=fill, color=None)
    c.path(jar_line(x, y, wide, high), color="ink", width=1.3 * k)
    c.path([(x - wide * 0.40, y + high), (x + wide * 0.40, y + high)], color="ink", width=1.6 * k)


def leaves(c, x, y, wide, high, fill, k=1.0):
    """Four layers of pressed leaves in a jar that stands on y."""
    for i in range(4):
        v = y + high * (0.09 + 0.155 * i)
        e = 0.03 * high * (-1) ** i
        c.polygon(closed((x - 0.43 * wide, v), (x - 0.15 * wide, v + 0.10 * high + e), (x + 0.20 * wide, v + 0.07 * high - e), (x + 0.43 * wide, v + 0.03 * high),
                         (x + 0.10 * wide, v - 0.02 * high)), fill=fill, color="ink", width=0.6 * k)


def loaf(c, x, y, wide, high, k=1.0):
    """A whole loaf that stands on y."""
    c.polygon(closed((x - wide / 2, y + 0.03), (x - 0.46 * wide, y + 0.72 * high), (x, y + high), (x + 0.46 * wide, y + 0.72 * high), (x + wide / 2, y + 0.03), (x, y)),
              fill=CRUST, color="ink", width=1.1 * k)
    for u in (-0.22, 0.02, 0.26):
        line(c, (x + (u - 0.06) * wide, y + 0.66 * high), (x + (u + 0.05) * wide, y + 0.86 * high), width=0.9 * k)


HOLES = [(-0.30, 0.30, 0.055), (-0.13, 0.52, 0.075), (0.10, 0.62, 0.05), (0.27, 0.45, 0.07), (0.05, 0.33, 0.06), (-0.18, 0.18, 0.04), (0.22, 0.18, 0.05), (-0.34, 0.60, 0.035), (0.36, 0.68, 0.03), (0.02, 0.80, 0.03)]


def slice_(c, x, y, wide, high, k=1.0):
    """The cut face of a loaf, with ten holes."""
    p = closed((x - 0.44 * wide, y + 0.02 * high), (x - 0.42 * wide, y + 0.45 * high), (x - 0.50 * wide, y + 0.72 * high), (x - 0.26 * wide, y + 0.97 * high), (x, y + high),
               (x + 0.26 * wide, y + 0.97 * high), (x + 0.50 * wide, y + 0.72 * high), (x + 0.42 * wide, y + 0.45 * high), (x + 0.44 * wide, y + 0.02 * high), (x, y))
    c.polygon(p, fill=CRUMB, color=CRUST, width=2.6 * k)
    for u, v, r in HOLES:
        c.polygon(oval(x + u * wide, y + v * high, r * wide * 1.15, r * wide * 0.9), fill="white", color="ink", width=0.5 * k)


def spoon(c, x, y, long, fill=None, color="ink"):
    """A spoon seen from above, with the bowl of the spoon at the top."""
    c.path([(x, y), (x, y - 0.62 * long)], color=color, width=1.8)
    c.polygon(oval(x, y + 0.16 * long, 0.15 * long, 0.22 * long), fill=fill or "white", color=color, width=1.0)


def bottle(c, x, y, high, balloon, k=1.0):
    """A bottle that stands on y, with a balloon of the radius `balloon` on its neck, or a limp one if it is 0."""
    a, n = 0.21 * high, 0.075 * high
    p = [(x - n, y + high), (x - n, y + 0.80 * high), (x - a, y + 0.62 * high), (x - a, y + 0.04 * high), (x - a + 0.04 * high, y), (x + a - 0.04 * high, y),
         (x + a, y + 0.04 * high), (x + a, y + 0.62 * high), (x + n, y + 0.80 * high), (x + n, y + high)]
    c.polygon([(x - a, y + 0.42 * high), *p[3:7], (x + a, y + 0.42 * high)], fill=FAINT, color=None)
    c.path(p, color="ink", width=1.2 * k)
    top = y + high
    if balloon:
        b = balloon
        c.polygon(closed((x - n * 1.1, top - 0.05), (x - n * 1.1, top + 0.04), (x - 0.80 * b, top + 0.55 * b), (x - b, top + 1.25 * b), (x - 0.6 * b, top + 2.0 * b), (x, top + 2.25 * b),
                         (x + 0.6 * b, top + 2.0 * b), (x + b, top + 1.25 * b), (x + 0.80 * b, top + 0.55 * b), (x + n * 1.1, top + 0.04), (x + n * 1.1, top - 0.05)),
                  fill=GREY, color="ink", width=1.0 * k)
        line(c, (x - 0.62 * b, top + 1.25 * b), (x - 0.52 * b, top + 1.62 * b), (x - 0.30 * b, top + 1.85 * b), color="white", width=1.4 * k)
    else:
        c.polygon(closed((x - n * 1.1, top - 0.05), (x - n * 1.15, top + 0.06), (x - 0.02, top + 0.14), (x + 0.11, top + 0.12), (x + 0.21, top - 0.04), (x + 0.23, top - 0.17),
                         (x + 0.17, top - 0.15), (x + 0.13, top - 0.02), (x + n * 1.1, top + 0.0), (x + n * 1.1, top - 0.05)), fill=GREY, color="ink", width=1.0 * k)


def fish(c, x, y, long, k=1.0, fill=FAINT):
    q = put(x, y, long)
    c.polygon(q(closed((0.5, 0.0), (0.30, 0.12), (0.0, 0.16), (-0.30, 0.05), (-0.50, 0.15), (-0.44, 0.0), (-0.50, -0.15), (-0.30, -0.05), (0.0, -0.14), (0.30, -0.10))),
              fill=fill, color="ink", width=1.0 * k)
    c.polygon(q(oval(0.36, 0.03, 0.022)), fill="ink", color=None)
    line(c, *q([(0.24, 0.11), (0.20, 0.0), (0.24, -0.09)]), width=0.8 * k)
