"""Helpers shared by the figures of P1, Chapter 15, "Plants feed and clothe people". One unit of a drawing is one inch on the page."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "P1"
GREEN = "plastid"               # leaves and green stems
WALL = "wall"                   # carbohydrate, wood, straw
WATER = "water"                 # water of a paddy
GREY = tint("ink", 0.45)
PALE = tint("muted", 0.82)
FAINT = tint("muted", 0.90)
STRAW = tint("wall", 0.45)
FLESH = tint("wall", 0.60)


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
    """Places points of a drawing of length 1 with its middle at (x, y) and length s."""
    return lambda pts: sh.place(pts, (x, y), angle, s, flip)


def blade(c, x, y, s, angle, fill=GREEN, width=0.8, droop=0.0, broad=1.0):
    """A long narrow grass leaf, its base at (x, y), reaching up and out by s."""
    p = [(0.0, 0.0), (0.12, 0.45), (0.30, 0.80), (0.55 + droop, 0.98 + droop * 0.5), (0.80 + 2 * droop, 0.98 + droop)]
    q = put(x, y, s, angle=angle)
    pts = sh.spline(q(p), 10)
    nr = sh.normals(pts)
    t = np.linspace(0, 1, len(pts))
    v = 0.05 * s * broad * np.clip(1.2 - t, 0.05, 1)
    c.polygon(np.vstack([pts + nr * v[:, None], (pts - nr * v[:, None])[::-1]]), fill=fill, color="ink", width=width)


def tuft_roots(c, x, y, s, n=7, color=GREY):
    """A tuft of fine roots hanging from (x, y)."""
    rs = sh.rng(CODE, f"roots{x:.2f}")
    for k in range(n):
        u = (k / (n - 1) - 0.5) * 0.9
        lean = u * 0.6 + rs.uniform(-0.1, 0.1)
        c.spline([(x + u * 0.1 * s, y), (x + (u + lean * 0.4) * 0.5 * s, y - 0.5 * s),
                  (x + (u + lean) * 0.7 * s, y - s)], color=color, width=0.7, cap="round")


def grain_body(c, cx, cy, half_w, half_h, germ_frac, endosperm=True, n_dots=22, seed="g"):
    """A grain cut lengthwise: a pale body with a store of dots for the endosperm."""
    body = sh.blob(half_w, half_h, rough=0, n=60) + np.array([cx, cy])
    c.polygon(body, fill=tint(WALL, 0.62), color="ink", width=1.0)
    if endosperm:
        rs = sh.rng(CODE, "endo" + seed)
        for _ in range(n_dots):
            a = rs.uniform(0, 2 * np.pi)
            r = rs.uniform(0, 0.62)
            px = cx + r * half_w * np.cos(a)
            py = cy + germ_frac * half_h + r * half_h * 0.7 * np.sin(a)
            c.circle((px, py), 0.015 * (half_w + half_h), fill=tint(WALL, 0.2), color=None)
