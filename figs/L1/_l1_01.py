"""Helpers shared by the figures of L1, Chapter 1, "The questions of ecology"."""

import csv
import math
import os

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
GREEN = tint("plastid", 0.45)
LEAF = tint("plastid", 0.2)
WATER = tint("water", 0.78)
SOIL = tint("membrane", 0.68)
SITES = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "L1",
                     "salt-survey-sites", "extract")


def sites():
    """The region and the distance from the sea (km) of the 17 communities, sorted by the distance."""
    with open(os.path.join(SITES, "salt-survey-sites.csv"), encoding="utf-8") as f:
        return sorted((float(r["distance_km"]), r["region"]) for r in csv.DictReader(f))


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


def ant(c, x, y, s=1.0, turn=0.0, fill="ink", tail=None, width=0.6):
    """An ant from above, about 2s long, that walks in the direction `turn` (0 is to the right)."""
    for side in (-1, 1):
        for hip, knee, foot in (((0.18, 0.08), (0.36, 0.4), (0.66, 0.6)), ((0.05, 0.1), (0.0, 0.48), (-0.12, 0.78)),
                                ((-0.08, 0.08), (-0.36, 0.42), (-0.66, 0.72))):
            c.path(turned([(a, side * b) for a, b in (hip, knee, foot)], x, y, s, turn), color="ink", width=width)
        c.path(turned([(0.66, side * 0.06), (0.86, side * 0.3), (1.12, side * 0.22)], x, y, s, turn), color="ink",
               width=width)
    c.spline(turned(oval(-0.58, 0, 0.42, 0.27), x, y, s, turn), color="ink", width=width, closed=True, fill=tail or fill)
    c.spline(turned(oval(0.05, 0, 0.27, 0.13), x, y, s, turn), color="ink", width=width, closed=True, fill=fill)
    c.spline(turned(oval(0.52, 0, 0.22, 0.2), x, y, s, turn), color="ink", width=width, closed=True, fill=fill)


def termite(c, x, y, s=1.0, turn=0.0, width=0.6):
    """A termite worker from above, about 2s long: pale, with a broad waist and straight feelers like beads."""
    for side in (-1, 1):
        for hip, foot in (((0.25, 0.1), (0.4, 0.46)), ((0.1, 0.1), (0.08, 0.5)), ((-0.05, 0.1), (-0.25, 0.5))):
            c.path(turned([(hip[0], side * hip[1]), (foot[0], side * foot[1])], x, y, s, turn), color="ink", width=width)
        c.path(turned([(0.75, side * 0.1), (1.12, side * 0.3)], x, y, s, turn), color="ink", width=width)
    c.spline(turned(oval(-0.42, 0, 0.55, 0.27), x, y, s, turn), color="ink", width=width, closed=True, fill="white")
    c.spline(turned(oval(0.18, 0, 0.24, 0.19), x, y, s, turn), color="ink", width=width, closed=True, fill="white")
    c.spline(turned(oval(0.58, 0, 0.24, 0.23), x, y, s, turn), color="ink", width=width, closed=True,
             fill=tint("membrane", 0.55))


FISH = [(1.0, 0.0), (0.82, 0.17), (0.45, 0.31), (0.0, 0.3), (-0.42, 0.13), (-0.66, 0.07), (-0.66, -0.07), (-0.42, -0.13),
        (0.0, -0.27), (0.45, -0.27), (0.82, -0.14)]


def fish(c, x, y, s=0.5, facing=1, fill=None, width=0.7):
    """A fish from the side, 2s long."""
    fill = fill or tint("ink", 0.62)

    def at(pts):
        return turned(pts, x, y, s, 0, facing)
    c.polygon(at([(-0.6, 0.0), (-1.0, 0.3), (-0.9, 0.0), (-1.0, -0.3)]), fill=fill, color="ink", width=width)
    c.spline(at([(0.36, 0.28), (0.1, 0.5), (-0.24, 0.42), (-0.2, 0.2)]), color="ink", width=width, closed=True, fill=fill)
    c.spline(at(FISH), color="ink", width=width, closed=True, fill=fill)
    if s > 0.3:
        c.spline(at([(0.52, 0.24), (0.42, 0.0), (0.52, -0.22)]), color="ink", width=width * 0.8)
        c.spline(at([(0.2, -0.24), (0.0, -0.42), (-0.12, -0.38), (-0.04, -0.22)]), color="ink", width=width, closed=True,
                 fill=fill)
    c.circle(at([(0.74, 0.07)])[0], 0.045 * s, fill="ink", color=None)


def heron(c, x, y, h=1.0, facing=1, width=0.8):
    """A grey heron that stands, from the side, h high from the feet to the crown. (x, y) is between its feet."""
    def at(pts):
        return turned(pts, x, y, h, 0, facing)
    grey = tint("ink", 0.62)
    for hip, knee, foot in (((-0.03, 0.42), (-0.05, 0.22), (-0.02, 0.0)), ((0.03, 0.42), (0.04, 0.22), (0.07, 0.0))):
        c.path(at([hip, knee, foot]), color="ink", width=width * 1.5)
        c.path(at([(foot[0] - 0.03, 0.004), (foot[0] + 0.06, 0.0)]), color="ink", width=width)
    neck = [(0.13, 0.56), (0.2, 0.61), (0.21, 0.68), (0.14, 0.76), (0.1, 0.84), (0.12, 0.93), (0.18, 0.985), (0.25, 0.985),
            (0.3, 0.95), (0.27, 0.925), (0.2, 0.91), (0.17, 0.86), (0.2, 0.79), (0.28, 0.7), (0.27, 0.58), (0.18, 0.47),
            (0.08, 0.44)]
    c.spline(at([(0.0, 0.6)] + neck + [(-0.05, 0.42)]), color="ink", width=width, closed=True, fill=tint("ink", 0.86))
    c.spline(at([(0.16, 0.57), (0.02, 0.63), (-0.14, 0.58), (-0.29, 0.44), (-0.36, 0.34), (-0.24, 0.38), (-0.08, 0.41),
                 (0.08, 0.46)]), color="ink", width=width, closed=True, fill=grey)
    c.spline(at([(0.08, 0.56), (-0.06, 0.54), (-0.2, 0.45)]), color="ink", width=width * 0.7)
    c.polygon(at([(0.285, 0.968), (0.53, 0.925), (0.28, 0.93)]), fill=tint("membrane", 0.4), color="ink",
              width=width * 0.8)
    c.path(at([(0.25, 0.965), (0.17, 0.965), (0.0, 0.89)]), color="ink", width=width * 2.0)
    c.circle(at([(0.255, 0.952)])[0], 0.011 * h, fill="ink", color=None)


def rice(c, x, y, s=0.3, width=0.8):
    """A tuft of rice plants with two hanging ears."""
    for lean, tall in ((-0.7, 0.75), (-0.32, 1.0), (0.05, 1.1), (0.4, 0.95), (0.75, 0.7)):
        c.spline(bend((x + 0.1 * lean * s, y), (x + 0.25 * lean * s, y + 0.75 * tall * s), (x + lean * s, y + tall * s), 5),
                 color=LEAF, width=width)


def tree(c, x, y, h=1.0, width=0.7):
    """A broad tree, h high."""
    c.polygon([(x - 0.05 * h, y), (x + 0.05 * h, y), (x + 0.03 * h, y + 0.5 * h), (x - 0.03 * h, y + 0.5 * h)],
              fill=tint("membrane", 0.4), color="ink", width=width)
    c.spline(turned([(-0.32, 0.42), (-0.36, 0.62), (-0.24, 0.84), (0.0, 0.98), (0.24, 0.86), (0.36, 0.62), (0.3, 0.42),
                     (0.12, 0.36), (-0.12, 0.36)], x, y, h), color="ink", width=width, closed=True, fill=GREEN)


def litter(c, x0, x1, y0, y1, n, seed=1, s=0.17, width=0.5, edge="ink"):
    """n brown leaves that lie in the rectangle."""
    import random
    r = random.Random(seed)
    shape = [(-1.0, 0.0), (-0.45, 0.42), (0.3, 0.4), (1.0, 0.0), (0.3, -0.4), (-0.45, -0.42)]
    for k in range(n):
        x, y = r.uniform(x0 + s, x1 - s), r.uniform(y0 + s, y1 - s)
        t = r.uniform(0, 180)
        c.spline(turned(shape, x, y, s, t), color=edge, width=width, closed=True,
                 fill=tint("membrane", (0.55, 0.65, 0.78)[k % 3]))
        c.path(turned([(-0.9, 0.0), (0.9, 0.0)], x, y, s, t), color=edge, width=width * 0.7)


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


def pins(c, x, y, s=1.0):
    """A coast from above with the sea on the left, and three pins at growing distances from it."""
    coast = [(-0.55, 0.45), (-0.42, 0.22), (-0.55, 0.0), (-0.4, -0.2), (-0.5, -0.42)]
    c.polygon(turned([(-1.0, 0.45)] + coast + [(-1.0, -0.42)], x, y, s), fill=WATER, color=None)
    c.polygon(turned([(1.0, 0.45)] + coast + [(1.0, -0.42)], x, y, s), fill=tint("ink", 0.93), color=None)
    c.path(turned(coast, x, y, s), color="ink", width=0.9)
    for q, v in ((-0.25, 0.0), (0.22, -0.22), (0.78, 0.02)):
        c.path(turned([(q, v), (q, v + 0.26)], x, y, s), color="ink", width=0.9)
        c.circle((x + s * q, y + s * (v + 0.31)), 0.09 * s, fill="accent", color="ink", width=0.6)


def road(c, x, y, s=1.0):
    """A road in a cut on the left, with white grains of salt that get fewer to the right."""
    c.polygon(turned([(-1.0, -0.05), (1.0, -0.05), (1.0, -0.42), (-1.0, -0.42)], x, y, s), fill=SOIL, color="ink",
              width=0.8)
    c.polygon(turned([(-1.0, 0.04), (-0.42, 0.04), (-0.34, -0.05), (-1.0, -0.05)], x, y, s), fill=tint("ink", 0.35),
              color="ink", width=0.8)
    for q, v in ((-0.28, -0.13), (-0.2, -0.26), (-0.3, -0.35), (-0.08, -0.14), (-0.05, -0.31), (0.14, -0.2),
                 (0.36, -0.33), (0.68, -0.18)):
        c.circle((x + s * q, y + s * v), 0.05 * s, fill="white", color="ink", width=0.5)
    tree(c, x + 0.3 * s, y - 0.05 * s, 0.6 * s)
    tree(c, x + 0.75 * s, y - 0.05 * s, 0.6 * s)


def drop(c, x, y, s=0.12, fill=None):
    c.spline(turned([(0, 1.3), (0.55, 0.2), (0.5, -0.5), (0, -0.8), (-0.5, -0.5), (-0.55, 0.2)], x, y, s), color="ink",
             width=0.5, closed=True, fill=fill or tint("water", 0.5))


def plots(c, x, y, s=1.0):
    """Two square plots, one drop with water over the left and one with a grain of salt over the right."""
    for k, q in enumerate((-0.5, 0.5)):
        slab(c, x + s * (q - 0.38), x + s * (q + 0.38), y - 0.42 * s, y + 0.1 * s, SOIL, width=0.9)
        litter(c, x + s * (q - 0.36), x + s * (q + 0.36), y - 0.4 * s, y + 0.08 * s, 9, seed=k + 2, s=0.1 * s, width=0.4)
        drop(c, x + s * (q - 0.14), y + 0.3 * s, 0.1 * s)
        drop(c, x + s * (q + 0.14), y + 0.3 * s, 0.1 * s)
        if k:
            for d in (-0.14, 0.14):
                c.circle((x + s * (q + d), y + 0.28 * s), 0.035 * s, fill="white", color="ink", width=0.4)


LEVELS = ("conditions", "numbers", "food web", "energy and matter")


def ladder(c, x, y, run, rise, words_at=None, width=0.8):
    """Four steps that rise from left to right, with the names of the levels of an explanation."""
    for k, name in enumerate(LEVELS):
        x0 = x + k * run
        slab(c, x0, x0 + run, y, y + (k + 1) * rise, tint("accent", 0.9 - 0.13 * k), width=width)
        words(c, x0 + run / 2, y + (k + 1) * rise, name, pos="above", gap=1)
