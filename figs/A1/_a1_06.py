"""Helpers shared by the figures of A1, Chapter 6, "Flatworms and other small lives". One unit of a drawing is one inch on
the page. A small animal is drawn with the length 1 and its head to the right; `flip` turns the head to the left."""

import math

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "A1"
GREY = tint("ink", 0.42)
DARK = tint("ink", 0.25)
PALE = tint("ink", 0.80)
SHADE = tint("accent", 0.82)
WATER = tint("muted", 0.92)
FLAT = [(-0.50, 0), (-0.38, 0.075), (-0.05, 0.11), (0.28, 0.085), (0.33, 0.14), (0.40, 0.09), (0.50, 0), (0.40, -0.09), (0.33, -0.14), (0.28, -0.085),
        (-0.05, -0.11), (-0.38, -0.075)]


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


def oval(x, y, a, b=0.0, n=48):
    return sh.blob(a, b or a, rough=0, n=n) + np.array([x, y])


def put(x, y, s, flip=False, angle=0.0):
    """A function that places points of a drawing of the length 1 with its middle at (x, y) and the length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def bar(c, x0, x1, y, words, color="ink", above=False):
    """A scale bar from x0 to x1 with its length in words."""
    c.segment((x0, y), (x1, y), color=color, width=1.2)
    for x in (x0, x1):
        c.segment((x, y - 0.04), (x, y + 0.04), color=color, width=1.2)
    say(c, (x0 + x1) / 2, y + (0.13 if above else -0.13), words)


def flat_outline(n=10):
    """The smooth outline of a planarian of the length 1, head to the right."""
    return sh.spline(FLAT, n, closed=True)


def flatworm(c, x, y, s, color=GREY, eyes=True, flip=False, angle=0.0, edge=None, width=0.3):
    q = put(x, y, s, flip, angle)
    c.polygon(q(flat_outline()), fill=color, color=edge or color, width=width)
    if eyes:
        for v in (0.035, -0.035):
            c.circle(q([(0.39, v)])[0], max(0.010, 0.016 * s), fill="white", color=None)


def fluke(c, x, y, s, color=GREY, edge=None, width=0.3, flip=False, angle=0.0):
    """A leaf with a cone in front (right)."""
    q = put(x, y, s, flip, angle)
    pts = [(-0.50, 0), (-0.36, 0.10), (-0.05, 0.20), (0.22, 0.215), (0.345, 0.15), (0.38, 0.075), (0.46, 0.055), (0.50, 0.0)]
    pts = pts + [(u, -v) for u, v in pts[-2:0:-1]]
    c.spline(q(pts), closed=True, fill=color, color=edge or color, width=width)
    return q


def ribbonworm(c, x, y, s, color=GREY, tube="ink", flip=False):
    """A long worm with its proboscis out at the front (right)."""
    q = put(x, y, s, flip)
    t = np.linspace(0, 1, 40)
    p = np.stack([-0.5 + 0.68 * t, 0.07 * np.sin(2 * math.pi * t * 1.3)], axis=1)
    c.polygon(q(sh.tube(p, 0.085 * np.clip(np.minimum(t * 8, 1), 0.2, 1) ** 0.5)), fill=color, color=None)
    a = p[-1]
    c.spline(q([a, a + (0.08, 0.01), a + (0.16, 0.07), a + (0.24, 0.05), a + (0.28, -0.03), a + (0.34, -0.04)]), color=tube, width=1.4, cap="round")


def rotifer(c, x, y, s, color=GREY, gut=None):
    """A rotifer from the side, with its crown up; s is its height."""
    q = put(x, y, s)
    for u in np.linspace(-0.15, 0.15, 7):
        line(c, *q([(u, 0.40), (u * 1.25, 0.50)]), color="ink", width=0.6)
    c.spline(q([(-0.16, 0.40), (0.0, 0.42), (0.16, 0.40), (0.15, 0.30), (0.17, 0.05), (0.10, -0.20), (0.045, -0.34), (0.06, -0.50), (0.015, -0.42), (-0.03, -0.50), (-0.03, -0.34),
                (-0.10, -0.18), (-0.16, 0.05), (-0.15, 0.30)]), closed=True, fill=color, color=color, width=0.3)
    if gut:
        c.polygon(oval(*q([(0.0, 0.03)])[0], 0.08 * s, 0.13 * s), fill=gut, color=None)


def half_line(outline, x):
    """The part of a closed outline with the abscissa larger than x, cut along the vertical line there."""
    p = np.asarray(outline, float)
    out = []
    for a, b in zip(p, np.roll(p, -1, axis=0), strict=True):
        if a[0] >= x:
            out.append(a)
        if (a[0] >= x) != (b[0] >= x):
            out.append(a + (b - a) * (x - a[0]) / (b[0] - a[0]))
    return np.array(out)


def hatch(c, x0, y0, x1, y1, step=0.07, color="muted", width=0.5):
    """Slanting lines in the box."""
    h = y1 - y0
    for u in np.arange(x0 - h + step / 2, x1, step):
        a, b = max(u, x0), min(u + h, x1)
        c.segment((a, y0 + a - u), (b, y0 + b - u), color=color, width=width)


def tree(c, tips, x0, x1, top, dy, special=None, stem=0.12, width=1.2):
    """A tree in which one tip after the other parts, from the top down. Each tip is a list of lines of words. The branch of
    the tip `special` is in the accent."""
    n = len(tips)
    ys = [top - dy * k for k in range(n)]
    fy = [0.0] * (n - 1)
    fy[-1] = (ys[-1] + ys[-2]) / 2
    for k in range(n - 3, -1, -1):
        fy[k] = (ys[k] + fy[k + 1]) / 2
    fx = [x0 + stem + (x1 - x0 - stem) * k / (n - 1) for k in range(n - 1)]
    c.segment((x0, fy[0]), (fx[0], fy[0]), width=width)
    for k in range(n - 1):
        low = fy[k + 1] if k < n - 2 else ys[-1]
        end = fx[k + 1] if k < n - 2 else x1
        c.path([(x1, ys[k]), (fx[k], ys[k]), (fx[k], low), (end, low)], width=width)
    if special is not None:
        k = special
        f = fx[min(k, n - 2)]
        c.path([(x1, ys[k]), (f, ys[k]), (f, fy[min(k, n - 2)])], color="accent", width=2.2)
    for k, t in enumerate(tips):
        for i, words in enumerate(t):
            say(c, x1 + 0.05, ys[k] + 0.08 * (len(t) - 1) - 0.16 * i, words, pos="right", color="accent" if k == special else "ink")
