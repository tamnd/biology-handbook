"""Helpers shared by the figures of L1, Chapter 6, "Numbers that grow"."""

import csv
import math
import os

from bhb.figlib import tint

CODE = "L1"
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
GREEN = tint("plastid", 0.45)   # a frond of duckweed
PALE = tint("plastid", 0.72)    # a young frond
WATER = tint("water", 0.78)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CRANES = os.path.join(ROOT, "data", "L1", "crane-counts", "extract")
PARAKEETS = os.path.join(ROOT, "data", "L1", "seville-parakeets", "extract")


def rows(folder, name):
    """The rows of a table of the data set, with numbers as floats and an empty cell as None."""
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return [{k: float(v) if v else None for k, v in r.items()} for r in csv.DictReader(f)]


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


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


def slab(c, x0, x1, y0, y1, fill, edge="ink", width=0.7, dash="solid"):
    """An upright bar from y0 to y1."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, dash=dash)


def turned(pts, x, y, s, turn):
    """The points scaled by s, turned by `turn` degrees and moved to (x, y)."""
    t = math.radians(turn)
    return [(x + s * (a * math.cos(t) - b * math.sin(t)), y + s * (a * math.sin(t) + b * math.cos(t))) for a, b in pts]


# The outline of a frond from above. The narrow end, where the pockets are, is at (0, 0) and the wide end at (0, 2).
FROND = [(0.0, 0.0), (0.42, 0.18), (0.68, 0.66), (0.72, 1.2), (0.5, 1.78), (0.0, 2.0), (-0.5, 1.78), (-0.72, 1.2),
         (-0.68, 0.66), (-0.42, 0.18)]


def frond(c, x, y, s=1.0, turn=0.0, fill=GREEN, width=0.8, veins=True):
    """One frond of duckweed seen from above, 2s long. (x, y) is its narrow end; `turn` turns it to the left."""
    c.spline(turned(FROND, x, y, s, turn), color=tint("plastid", 0.0), width=width, closed=True, fill=fill)
    if veins:
        for v in ([(0, 0.3), (0, 1.0), (0, 1.7)], [(0.05, 0.3), (0.34, 0.95), (0.26, 1.5)],
                  [(-0.05, 0.3), (-0.34, 0.95), (-0.26, 1.5)]):
            c.spline(turned(v, x, y, s, turn), color=tint("plastid", 0.25), width=0.5)


def crane(c, x, y, h=1.0, facing=1, width=0.8, young=False):
    """A whooping crane that stands, from the side, h high from the ground to the crown. (x, y) is on the ground."""
    def at(pts):
        return [(x + facing * h * a, y + h * b) for a, b in pts]
    body = "white" if not young else tint("rna", 0.62)
    for foot, knee, hip in ((-0.05, -0.075, -0.05), (0.06, 0.045, 0.02)):
        c.path(at([(hip, 0.5), (knee, 0.27), (foot, 0.0)]), color="ink", width=width * 1.3)
        c.path(at([(foot - 0.03, 0.012), (foot, 0.0), (foot + 0.065, 0.0)]), color="ink", width=width)
    neck = [(0.13, 0.6), (0.215, 0.7), (0.165, 0.8), (0.17, 0.9), (0.225, 0.962), (0.285, 0.955), (0.3, 0.925),
            (0.255, 0.9), (0.232, 0.86), (0.245, 0.79), (0.285, 0.7), (0.235, 0.575), (0.12, 0.475)]
    c.spline(at([(-0.27, 0.52)] + bend((-0.24, 0.6), (-0.05, 0.68), (0.13, 0.6), 4)
                + neck[1:] + bend((0.1, 0.465), (-0.08, 0.42), (-0.24, 0.475), 4)),
             color="ink", width=width, closed=True, fill=body)
    c.spline(at([(-0.12, 0.56), (-0.24, 0.55), (-0.33, 0.43), (-0.3, 0.37), (-0.24, 0.44), (-0.2, 0.4), (-0.16, 0.47),
                 (-0.1, 0.49)]), color="ink", width=width * 0.8, closed=True, fill=body)
    c.polygon(at([(0.293, 0.95), (0.445, 0.9), (0.29, 0.917)]), fill=tint("membrane", 0.4), color="ink", width=width * 0.7)
    if not young:
        c.spline(at([(0.19, 0.945), (0.235, 0.972), (0.29, 0.955), (0.262, 0.944)]), color="accent", width=0.4,
                 closed=True, fill="accent")
    c.circle(at([(0.262, 0.93)])[0], 0.009 * h, fill="ink", color=None)


def parakeet(c, x, y, s=1.0, ring=True, width=0.8):
    """A parakeet on a branch, from the side, looking to the right, about 4s long with its tail. (x, y) is its foot."""
    def at(pts):
        return [(x + s * a, y + s * b) for a, b in pts]
    green, dark = tint("plastid", 0.5), tint("plastid", 0.25)
    c.polygon(at([(-0.42, 0.35), (-0.1, 0.12), (-0.92, -2.35), (-1.02, -2.3)]), fill=dark, color="ink", width=width)
    c.spline(at([(-0.3, 0.1), (-0.55, 0.7), (-0.42, 1.35), (-0.1, 1.72), (0.22, 1.86), (0.52, 1.74), (0.62, 1.46),
                 (0.5, 1.16), (0.46, 0.72), (0.24, 0.2), (0.0, 0.0)]), color="ink", width=width, closed=True, fill=green)
    c.spline(at([(-0.42, 1.18), (-0.12, 1.12), (0.04, 0.7), (-0.14, 0.2), (-0.52, -0.55), (-0.56, 0.2)]), color="ink",
             width=width * 0.8, closed=True, fill=dark)
    c.spline(at([(0.54, 1.68), (0.76, 1.62), (0.8, 1.38), (0.7, 1.2), (0.66, 1.36), (0.55, 1.4)]), color="ink",
             width=width * 0.8, closed=True, fill="accent" if ring else tint("membrane", 0.5))
    if ring:
        c.spline(at([(0.55, 1.3), (0.36, 1.2), (0.1, 1.22), (-0.14, 1.4), (-0.2, 1.62)]), color="ink", width=1.7)
        c.spline(at([(-0.16, 1.36), (0.02, 1.22), (0.12, 1.17)]), color="accent", width=1.3)
    c.circle(at([(0.36, 1.54)])[0], 0.06 * s, fill="ink", color="ink", width=0.4)
    for q in (0.02, 0.2):
        c.path(at([(q, 0.12), (q + 0.02, -0.1)]), color="ink", width=width * 1.4)


def rice(c, x, y, s=0.3, width=0.7):
    """A tuft of rice plants."""
    for lean, tall in ((-0.7, 0.75), (-0.32, 1.0), (0.05, 1.1), (0.4, 0.95), (0.75, 0.7)):
        c.spline(bend((x + 0.1 * lean * s, y), (x + 0.25 * lean * s, y + 0.75 * tall * s), (x + lean * s, y + tall * s), 5),
                 color=tint("plastid", 0.2), width=width)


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
