"""Helpers shared by the figures of L1, Chapter 4, "The niche"."""

import csv
import math
import os

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", os.path.basename(os.path.dirname(os.path.abspath(__file__))))
GRASSES = os.path.join(DATA, "water-table-grasses", "extract")
SHRIMPS = os.path.join(DATA, "shrimp-larvae", "extract")
BULBULS = os.path.join(DATA, "bulbul-map", "extract")

# The made-up island of 06-from-dots-to-a-map.md: the coldest month (deg C) and the rain (mm a year) of each square.
ISLAND = {"A": (18, 2600), "B": (14, 2800), "C": (16, 1800), "D": (20, 1100), "E": (20, 2400), "F": (11, 3000),
          "G": (13, 1900), "H": (21, 900), "I": (22, 2000), "J": (19, 2200), "K": (20, 1500), "L": (23, 1000)}
SEEN = "ACEI"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def rows(folder: str, name: str) -> list[dict]:
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def oval(x, y, a, b, turn=0.0, n=24):
    """The points of an ellipse with half axes a and b, turned by `turn` degrees."""
    t = math.radians(turn)
    out = []
    for k in range(n):
        s = 2 * math.pi * k / n
        p, q = a * math.cos(s), b * math.sin(s)
        out.append((x + p * math.cos(t) - q * math.sin(t), y + p * math.sin(t) + q * math.cos(t)))
    return out


def bend(p, q, r, n=14):
    """Points of the curve from p to r that is pulled towards q."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * q[0] + t * t * r[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * q[1] + t * t * r[1]) for t in (k / n for k in range(n + 1))]


def words(c, x, y, *lines, step=0.4, pos="center", **kw):
    """Lines of words, the first at y and each next one `step` lower."""
    for k, line in enumerate(lines):
        c.text((x, y - k * step), "\\strut " + line, pos=pos, size=kw.get("size", "footnotesize"),
               color=kw.get("color", "ink"))


def whole(c, x, y, s, parts, fill, facing=1, width=0.8):
    """Closed outlines that melt into one body: first all of them with a line, then all of them without."""
    out = [[(x + facing * s * a, y + s * b) for a, b in pts] for pts in parts]
    for pts in out:
        c.spline(pts, color="ink", width=2 * width, closed=True, fill="ink")
    for pts in out:
        c.spline(pts, color=None, closed=True, fill=fill)


def leg(x, top, foot=0.0, a=0.11, b=0.07, lean=0.0, toe=0.1):
    """A leg from (x, top) down to the ground, with a paw to the right."""
    z = x + lean
    return [(x - a, top), (x + a, top), (z + b, foot + 0.18), (z + b + toe, foot + 0.06), (z + b + toe, foot),
            (z - b, foot), (z - b, foot + 0.18)]


def eye(c, x, y, s, a, b, facing=1, r=0.035):
    c.circle((x + facing * s * a, y + s * b), r * s, fill="ink", color=None)


def fox(c, x, y, s=1.0, facing=1, width=0.8):
    """An arctic fox in its white winter coat, about 2.2s long, with its feet at y."""
    body = [(-0.66, 0.68), (-0.35, 0.9), (0.2, 0.92), (0.62, 0.95), (0.74, 0.7), (0.55, 0.42), (0.1, 0.4), (-0.4, 0.42),
            (-0.64, 0.5)]
    tail = [(-0.52, 0.72), (-0.86, 0.72), (-1.22, 0.5), (-1.32, 0.24), (-1.12, 0.2), (-0.8, 0.36), (-0.52, 0.5)]
    head = [(0.5, 0.86), (0.6, 1.13), (0.84, 1.16), (1.02, 1.03), (1.24, 0.92), (1.25, 0.86), (1.0, 0.8), (0.78, 0.72)]
    ears = [[(0.58, 1.08), (0.6, 1.3), (0.68, 1.3), (0.76, 1.12)], [(0.76, 1.12), (0.82, 1.3), (0.9, 1.28), (0.92, 1.08)]]
    legs = [leg(-0.5, 0.6), leg(-0.26, 0.55), leg(0.4, 0.6), leg(0.62, 0.62)]
    whole(c, x, y, s, legs + [tail, body, head] + ears, "white", facing, width)
    eye(c, x, y, s, 0.95, 0.99, facing)
    c.circle((x + facing * s * 1.25, y + 0.9 * s), 0.04 * s, fill="ink", color=None)


def shrub_leaves(c, x0, x1, y0, y1, rnd, step=0.16, size=0.12, edge=0.35, width=0.35):
    """Many small hard leaves in a band with an uneven edge below and above."""
    n = int((x1 - x0) / step)
    for i in range(n + 1):
        x = x0 + i * step
        lo = y0 + edge * (0.5 + 0.5 * math.sin(2.3 * x + 1)) * 0.8
        hi = y1 - edge * (0.5 + 0.5 * math.sin(1.7 * x))
        y = lo
        while y < hi:
            u, v = x + rnd.uniform(-0.06, 0.06), y + rnd.uniform(-0.05, 0.05)
            shade = rnd.choice((0.35, 0.5, 0.62))
            c.spline(oval(u, v, size, size * 0.42, rnd.uniform(0, 180), 8), color="ink", width=width, closed=True,
                     fill=tint("accent", shade))
            y += step * 0.85


def pine(c, x, y, s=1.0, width=0.8):
    """A radiata pine, about 3s high: a bare trunk below and dark rounded masses of needles above."""
    c.polygon([(x - 0.11 * s, y), (x + 0.11 * s, y), (x + 0.05 * s, y + 2.3 * s), (x - 0.05 * s, y + 2.3 * s)],
              fill=tint("ink", 0.5), color="ink", width=width)
    for a, b, p in ((-0.55, 1.35, 1.0), (0.6, 1.5, 1.15), (-0.45, 1.95, 1.6), (0.42, 2.15, 1.8)):
        c.segment((x, y + p * s), (x + a * s, y + b * s), color="ink", width=1.3 * width)
    mass = [oval(-0.62, 1.42, 0.42, 0.2, 8, 12), oval(0.62, 1.56, 0.44, 0.2, -6, 12), oval(-0.42, 1.98, 0.42, 0.22, 10, 12),
            oval(0.4, 2.16, 0.4, 0.22, -8, 12), oval(0.0, 2.55, 0.42, 0.34, 0, 12), oval(0.0, 1.75, 0.3, 0.16, 0, 12)]
    whole(c, x, y, s, mass, tint("accent", 0.45), width=width)


def frame(c, xr, yr, xname="", yname="", xticks=(), yticks=(), xticklabels=None, yticklabels=None, xgap=16.0,
          over=(0.03, 0.06)):
    """The axes of a plot in the units of the data, with names in words. xgap is how far (points) the name of the x
    axis is under the axis; the name of the y axis starts at the axis and stands above its end."""
    from bhb.figlib import physics as ph
    (x0, x1), (y0, y1) = xr, yr
    ox, oy = over[0] * (x1 - x0), over[1] * (y1 - y0)
    ph.Frame(c, xr, yr).axes("", "", xticks=xticks, yticks=yticks, xticklabels=xticklabels, yticklabels=yticklabels,
                             grid=False, over=(ox, oy))
    if xname:
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, size="footnotesize", color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, size="footnotesize", color="mutedtext")


def box(c, x0, x1, y0, y1, fill=None, edge="ink", width=0.7, dash="solid"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, dash=dash)


def square_of(k):
    """The lower left corner of square k (0 to 11) of the island: three rows of four, A at the upper left."""
    return k % 4, 2 - k // 4


def cross(c, x, y, r, color="ink", width=0.9):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width)
