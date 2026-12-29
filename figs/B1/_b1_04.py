"""Helpers shared by the figures of B1, Chapter 4, "Small cells and giants". One unit of a drawing is one inch on the page."""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape as sh

CODE = "B1"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
SHADE = tint("accent", 0.82)
GREEN = tint("plastid", 0.45)
WATER = tint("water", 0.86)
SAP = tint("water", 0.78)
LAYER = tint("plastid", 0.70)
MUD = tint("membrane", 0.35)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def bar(c, x, y, long, words):
    """A scale bar of the length `long` in inches."""
    c.path([(x, y), (x + long, y)], color="ink", width=1.6)
    say(c, x + long / 2, y - 0.03, words, pos="below", gap=0.5)


def curve(pts, n=160):
    """A smooth line through the points with n points at equal steps."""
    p = sh.spline(np.asarray(pts, float), 24)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)


def rod(pts, wide, n=120):
    """The outline of a rod of constant width with round ends round the line pts. The ends lie at the ends of the line."""
    p = curve(pts, 400)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))])
    r, end = wide / 2, d[-1]
    a = r * (1 - np.cos(np.linspace(0, np.pi / 2, 16)))
    t = np.concatenate([a, np.linspace(r, end - r, n)[1:-1], end - a[::-1]])
    p = np.stack([np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])], axis=1)
    e = np.minimum(t, end - t)
    v = np.where(e < r, np.sqrt(np.clip(r * r - (r - e) ** 2, 0, None)), r)
    g = np.gradient(p, t, axis=0)
    g /= np.hypot(*g.T)[:, None]
    m = np.stack([-g[:, 1], g[:, 0]], axis=1) * v[:, None]
    return np.vstack([p + m, (p - m)[-2:0:-1]])


def oval(x, y, a, b, n=60):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1)


def ball(c, x, y, r, fill=SHADE, width=1.1):
    c.circle((x, y), r, fill=fill, color="ink", width=width)


def dots(c, pts, r=1.1, color="accent"):
    for p in pts:
        c.circle(p, r / 72, fill=color, color=None)


def heterocyst(c, x, y, a, b, width=0.9):
    """A larger pale cell with a thick double wall."""
    c.polygon(oval(x, y, a, b), fill="white", color="ink", width=width)
    c.polygon(oval(x, y, a - 0.035, b - 0.035), fill=FAINT, color="ink", width=0.5)


def scatter(rng, n, box, keep, gap):
    """n random points in the box (x0, x1, y0, y1) for which keep(x, y) holds, at least gap apart."""
    out = []
    for _ in range(40000):
        p = np.array([rng.uniform(box[0], box[1]), rng.uniform(box[2], box[3])])
        if keep(*p) and all(np.hypot(*(p - q)) > gap for q in out):
            out.append(p)
            if len(out) == n:
                break
    return out
