"""Helpers shared by the figures of L1, Chapter 14, "Patches on a map"."""

import math

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
GREEN = tint("plastid", 0.45)
CORE = tint("plastid", 0.25)
EDGE = tint("plastid", 0.78)
LEAF = tint("plastid", 0.2)
WATER = tint("water", 0.78)
SOIL = tint("membrane", 0.68)
BARE = tint("membrane", 0.88)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def turned(pts, x, y, s=1.0, turn=0.0, flip=1):
    """The points scaled by s, turned by `turn` degrees and moved to (x, y). flip = -1 mirrors them first."""
    t = math.radians(turn)
    return [(x + s * (flip * a * math.cos(t) - b * math.sin(t)), y + s * (flip * a * math.sin(t) + b * math.cos(t)))
            for a, b in pts]


def oval(x, y, a, b, turn=0.0, n=24):
    """The points of an ellipse with half axes a and b, turned by `turn` degrees."""
    return turned([(a * math.cos(2 * math.pi * k / n), b * math.sin(2 * math.pi * k / n)) for k in range(n)], x, y, 1.0,
                  turn)


def bend(p, q, r, n=14):
    """Points of the curve from p to r that is pulled towards q."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * q[0] + t * t * r[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * q[1] + t * t * r[1]) for t in (k / n for k in range(n + 1))]


def slab(c, x0, x1, y0, y1, fill, edge="ink", width=0.7, dash="solid"):
    """A rectangle with its sides along the axes."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, dash=dash)


def words(c, x, y, text, color="ink", pos="center", gap=2.2):
    c.text((x, y), "\\strut " + text, pos=pos, size="footnotesize", color=color, gap=gap)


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
        c.text(((x0 + x1) / 2, y0), xname, pos="below", gap=xgap, color="mutedtext")
    if yname:
        c.text((x0, y1 + oy), yname, pos="above right", gap=2, color="mutedtext")


def tall(c, x, y, h=1.0, r=0.17, width=0.6, fill=GREEN):
    """A tall forest tree with a high crown, h high. r is the half width of the crown as a share of h."""
    c.polygon([(x - 0.028 * h, y), (x + 0.028 * h, y), (x + 0.02 * h, y + 0.66 * h), (x - 0.02 * h, y + 0.66 * h)],
              fill=tint("membrane", 0.4), color="ink", width=width)
    pts = [(-0.75, 0.58), (-1.0, 0.7), (-0.92, 0.84), (-0.5, 0.95), (0.0, 1.0), (0.55, 0.94), (0.95, 0.83), (1.0, 0.69),
           (0.7, 0.58), (0.2, 0.55), (-0.3, 0.55)]
    c.spline([(x + r * h * a, y + h * b) for a, b in pts], color="ink", width=width, closed=True, fill=fill)


def bare(c, x, y, h=1.0, width=0.9):
    """A dead tree that stands without leaves."""
    c.path([(x, y), (x, y + 0.95 * h)], color="ink", width=2 * width)
    for v, q, t in ((0.55, -0.13, 0.72), (0.62, 0.14, 0.8), (0.74, -0.1, 0.9), (0.8, 0.08, 0.95)):
        c.path([(x, y + v * h), (x + q * h, y + t * h)], color="ink", width=width)


def square(c, x, y, a, d=0.0, width=0.8):
    """A square patch with its lower left corner at (x, y). With a reach d the core is dark and the edge pale."""
    slab(c, x, x + a, y, y + a, EDGE if d else GREEN, width=width)
    if d and a > 2 * d:
        slab(c, x + d, x + a - d, y + d, y + a - d, CORE, edge=None)


def bar(c, x, y, length, label):
    """A scale bar with its left end at (x, y) and its words on the right."""
    c.segment((x, y), (x + length, y), color="ink", width=1.8)
    words(c, x + length, y, label, pos="right", gap=3)


def sun(c, x, y, r):
    for k in range(10):
        t = 2 * math.pi * k / 10
        c.path([(x + 1.3 * r * math.cos(t), y + 1.3 * r * math.sin(t)), (x + 1.8 * r * math.cos(t), y + 1.8 * r * math.sin(t))],
               color="ink", width=0.7)
    c.circle((x, y), r, fill=tint("accent", 0.6), color="ink", width=0.7)


def mangrove(c, x, y, s=1.0, width=0.7):
    """A small island of red mangrove from the side, 2s wide: a round crown on roots like stilts, over water at y."""
    for q0, q1 in ((-0.45, -0.75), (-0.3, -0.45), (-0.12, -0.18), (0.12, 0.15), (0.3, 0.45), (0.45, 0.75)):
        c.spline(bend((x + q0 * s, y + 0.5 * s), (x + q1 * s, y + 0.4 * s), (x + q1 * s, y - 0.06 * s), 6), color="ink",
                 width=1.6 * width)
    pts = [(-0.9, 0.44), (-1.05, 0.62), (-0.98, 0.84), (-0.82, 0.92), (-0.78, 1.12), (-0.55, 1.27), (-0.36, 1.26),
           (-0.18, 1.42), (0.12, 1.42), (0.28, 1.3), (0.52, 1.3), (0.74, 1.12), (0.78, 0.96), (0.98, 0.84), (1.05, 0.62),
           (0.88, 0.44), (0.62, 0.46), (0.4, 0.36), (0.1, 0.44), (-0.2, 0.36), (-0.55, 0.46)]
    c.spline([(x + s * a, y + s * b) for a, b in pts], color="ink", width=width, closed=True, fill=GREEN)


def bird(c, x, y, s=0.2):
    """A small bird that sits, from the side, about 2s long, with its head to the right."""
    c.spline(turned([(0.95, 0.35), (0.7, 0.62), (0.38, 0.55), (0.1, 0.25), (-0.5, 0.0), (-1.05, -0.12), (-0.5, -0.24),
                     (0.05, -0.38), (0.5, -0.15), (0.72, 0.2)], x, y, s), color="ink", width=0.4, closed=True, fill="ink")


def butterfly(c, x, y, s=0.3, turn=0.0, width=0.6):
    for side in (-1, 1):
        for wing in ([(0.05, 0.05), (0.75, 0.9), (0.95, 0.55), (0.6, 0.15)], [(0.0, 0.0), (0.0, 0.7), (-0.5, 0.75), (-0.6, 0.35)]):
            c.spline(turned([(p, side * q) for p, q in wing], x, y, s, turn), color="ink", width=width, closed=True,
                     fill=tint("accent", 0.5))
        c.path(turned([(0.45, 0.0), (0.85, side * 0.22)], x, y, s, turn), color="ink", width=0.8 * width)
    c.path(turned([(-0.55, 0.0), (0.5, 0.0)], x, y, s, turn), color="ink", width=2 * width)
