"""Helpers shared by the figures of L1, Chapter 15, "Energy"."""

import csv
import math
import os

from bhb.figlib import tint

CODE = os.path.basename(os.path.dirname(os.path.abspath(__file__)))
TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)
GREEN = tint("plastid", 0.45)
LEAF = tint("plastid", 0.2)
WATER = tint("water", 0.78)
MUD = tint("membrane", 0.6)
SUN = tint("rna", 0.55)
HEAT = "accent"            # each arrow of heat in the chapter has this colour and a wavy line
_DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", CODE)
BUDGETS = os.path.join(_DATA, "energy-budgets", "extract")
TIGERS = os.path.join(_DATA, "tigers-and-prey", "extract")

# One letter and one colour for each kind of feeder, in the whole volume.
ROLE = {"P": GREEN, "H": tint("rna", 0.55), "C": tint("protein", 0.6), "D": tint("membrane", 0.62)}


def rows(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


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


def role(c, x, y, letter, r=0.3, width=0.9):
    """The sign of a feeder: a circle with its letter."""
    c.circle((x, y), r, fill=ROLE[letter], color="ink", width=width)
    c.text((x, y), letter, pos="center", size="footnotesize")


def heat(c, x, y, length=0.9, turn=0.0, waves=2.5, amp=0.09, width=1.2):
    """A wavy arrow of heat that starts at (x, y) and goes in the direction `turn`."""
    n = 40
    body = [(0.8 * length * k / n, amp * math.sin(2 * math.pi * waves * k / n)) for k in range(n + 1)]
    c.path(turned(body, x, y, 1.0, turn), color=HEAT, width=width)
    c.path(turned([(0.8 * length, 0.0), (length, 0.0)], x, y, 1.0, turn), color=HEAT, width=width, arrow="->")


def sun(c, x, y, r=0.4, rays=12, width=0.8):
    for k in range(rays):
        a = 2 * math.pi * k / rays
        c.segment((x + 1.22 * r * math.cos(a), y + 1.22 * r * math.sin(a)),
                  (x + 1.6 * r * math.cos(a), y + 1.6 * r * math.sin(a)), color=tint("rna", 0.2), width=width)
    c.circle((x, y), r, fill=SUN, color="ink", width=width)


def rice(c, x, y, s=1.0, width=1.0, grain=True):
    """One rice plant, s high: long leaves and one ear that hangs, with its grains."""
    for lean, tall in ((-0.42, 0.62), (0.4, 0.55), (-0.2, 0.86), (0.24, 0.8)):
        c.spline(bend((x, y), (x + 0.3 * lean * s, y + 0.95 * tall * s), (x + lean * s, y + 0.86 * tall * s), 8), color=LEAF,
                 width=width * 1.3)
    stem = bend((x, y), (x + 0.02 * s, y + 1.25 * s), (x + 0.34 * s, y + 0.72 * s), 24)
    c.spline(stem, color=LEAF, width=width)
    if grain:
        for k in range(13, 25):
            (a, b), side = stem[k], (-1) ** k
            c.spline(oval(a + 0.02 * s * side, b - 0.02 * s, 0.036 * s, 0.018 * s, 70), color="ink", width=0.35, closed=True,
                     fill=tint("rna", 0.45))


def hopper(c, x, y, s=0.2, facing=1, width=0.5):
    """A grasshopper from the side, about 2s long."""
    def at(pts):
        return turned(pts, x, y, s, 0, facing)
    brown = tint("membrane", 0.3)
    c.path(at([(0.4, -0.1), (0.55, -0.5)]), color="ink", width=width)
    c.path(at([(0.1, -0.12), (0.12, -0.5)]), color="ink", width=width)
    c.path(at([(0.78, 0.28), (1.15, 0.6)]), color="ink", width=width)
    c.spline(at([(0.95, 0.12), (0.8, 0.32), (0.4, 0.26), (-0.4, 0.2), (-1.1, 0.02), (-0.5, -0.14), (0.3, -0.2),
                 (0.8, -0.1)]), color="ink", width=width, closed=True, fill=brown)
    c.path(at([(0.0, -0.05), (-0.55, 0.62), (-0.85, -0.5)]), color="ink", width=width * 1.9)


def frog(c, x, y, s=0.4, facing=1, width=0.7):
    """A frog that sits, from the side, about 2s long."""
    def at(pts):
        return turned(pts, x, y, s, 0, facing)
    skin = tint("wall", 0.3)
    c.spline(at([(-0.85, 0.1), (-0.6, 0.55), (0.1, 0.95), (0.42, 1.1), (0.62, 1.05), (0.98, 0.78), (0.9, 0.6), (0.6, 0.42),
                 (0.45, 0.1), (-0.2, 0.0)]), color="ink", width=width, closed=True, fill=skin)
    c.spline(at([(-0.95, 0.12), (-0.62, 0.52), (-0.18, 0.42), (-0.1, 0.12), (0.1, -0.02), (-0.6, -0.04)]), color="ink",
             width=width, closed=True, fill=skin)
    c.path(at([(0.45, 0.42), (0.5, 0.12), (0.66, -0.03), (0.86, -0.03)]), color="ink", width=width * 2.0)
    c.path(at([(0.96, 0.72), (0.62, 0.66)]), color="ink", width=width * 0.8)
    c.circle(at([(0.52, 1.02)])[0], 0.14 * s, fill="white", color="ink", width=width * 0.8)
    c.circle(at([(0.55, 1.02)])[0], 0.06 * s, fill="ink", color=None)


def hawk(c, x, y, s=1.0, turn=0.0, width=0.8):
    """A hawk that glides, from below, 2s between the tips of its wings."""
    dark = tint("ink", 0.3)
    c.polygon(turned([(-0.08, -0.12), (-0.2, -0.56), (0.0, -0.6), (0.2, -0.56), (0.08, -0.12)], x, y, s, turn), fill=dark,
              color="ink", width=width)
    for side in (1, -1):
        wing = [(0.05, 0.16), (0.42, 0.3), (0.72, 0.24), (0.96, 0.1), (0.9, 0.05), (1.0, 0.0), (0.88, -0.03), (0.95, -0.1),
                (0.8, -0.1), (0.5, -0.12), (0.06, -0.2)]
        c.polygon(turned(wing, x, y, s, turn, side), fill=dark, color="ink", width=width)
    c.spline(turned(oval(0, 0, 0.11, 0.3), x, y, s, turn), fill=dark, color="ink", width=width, closed=True)
    c.spline(turned(oval(0, 0.32, 0.08, 0.1), x, y, s, turn), fill=dark, color="ink", width=width, closed=True)


CARP = [(1.0, -0.02), (0.86, 0.16), (0.5, 0.36), (0.08, 0.42), (-0.4, 0.2), (-0.7, 0.08), (-0.7, -0.08), (-0.42, -0.16),
        (0.0, -0.32), (0.45, -0.32), (0.84, -0.17)]


def carp(c, x, y, s=1.0, facing=1, width=0.8, fill=None, new=False):
    """A carp from the side, 2s long. new=True marks a darker band along its back."""
    def at(pts):
        return turned(pts, x, y, s, 0, facing)
    skin = fill or tint("ink", 0.66)
    c.spline(at([(0.34, 0.36), (0.2, 0.62), (-0.1, 0.52), (-0.42, 0.42), (-0.36, 0.16)]), color="ink", width=width,
             closed=True, fill=skin)
    c.polygon(at([(-0.62, 0.0), (-1.05, 0.36), (-0.9, 0.0), (-1.05, -0.36)]), fill=skin, color="ink", width=width)
    c.spline(at([(0.1, -0.3), (-0.08, -0.52), (-0.2, -0.46), (-0.1, -0.24)]), color="ink", width=width, closed=True, fill=skin)
    c.spline(at(CARP), color="ink", width=width, closed=True, fill=skin)
    if new:
        top = [(0.86, 0.16), (0.5, 0.36), (0.08, 0.42), (-0.4, 0.2), (-0.7, 0.08)]
        c.polygon(at(top + [(-0.4, 0.06), (0.08, 0.22), (0.5, 0.2)]), fill=tint("ink", 0.22), color=None)
        c.spline(at(CARP), color="ink", width=width, closed=True)
    if s > 0.4:
        c.spline(at([(0.62, 0.3), (0.5, 0.02), (0.6, -0.26)]), color="ink", width=width * 0.8)
        c.path(at([(0.94, -0.09), (0.97, -0.22)]), color="ink", width=width * 0.8)
        for q in (0.3, 0.1, -0.1, -0.3):
            for v in (0.12, 0.0, -0.12):
                c.path(at([(q, v + 0.05), (q - 0.05, v), (q, v - 0.05)]), color="muted", width=width * 0.6)
    c.circle(at([(0.78, 0.08)])[0], 0.045 * s, fill="ink", color=None)


def snail(c, x, y, s=0.3, facing=1, width=0.7):
    def at(pts):
        return turned(pts, x, y, s, 0, facing)
    c.spline(at([(-0.95, -0.1), (-0.3, 0.12), (0.5, 0.12), (0.85, 0.42), (1.05, 0.36), (1.0, 0.05), (0.75, -0.12)]),
             color="ink", width=width, closed=True, fill=tint("membrane", 0.75))
    c.path(at([(0.96, 0.38), (1.15, 0.68)]), color="ink", width=width)
    c.circle(at([(-0.05, 0.42)])[0], 0.46 * s, fill=ROLE["H"], color="ink", width=width)
    turn = [(-0.05 + 0.36 * (1 - k / 26) * math.cos(0.5 * k), 0.42 + 0.36 * (1 - k / 26) * math.sin(0.5 * k)) for k in range(26)]
    c.spline(at(turn), color="ink", width=width * 0.7)


def weed(c, x, y, h=1.0, sway=0.12, width=0.9):
    """A pondweed: a stem that sways, with narrow leaves on both sides."""
    stem = [(x + sway * h * math.sin(3.2 * k / 8), y + h * k / 8) for k in range(9)]
    c.spline(stem, color=LEAF, width=width)
    for k in range(1, 9):
        a, b = stem[k]
        for side in (-1, 1):
            c.path([(a, b), (a + side * 0.15 * h, b + 0.1 * h)], color=LEAF, width=width * 1.4)


def bottle(c, x, y, s=1.0, dark=False, width=0.9):
    """A bottle with a stopper, 2s high, its neck at the top. (x, y) is its middle."""
    shape = [(-0.42, -0.98), (-0.42, 0.25), (-0.16, 0.58), (-0.16, 0.8), (0.16, 0.8), (0.16, 0.58), (0.42, 0.25),
             (0.42, -0.98)]
    c.polygon(turned(shape, x, y, s), fill="muted" if dark else tint("water", 0.88), color="ink", width=width)
    c.polygon(turned([(-0.2, 0.8), (0.2, 0.8), (0.2, 0.98), (-0.2, 0.98)], x, y, s), fill=tint("membrane", 0.45), color="ink",
              width=width)
    if not dark:
        for q, v in ((-0.24, -0.7), (0.05, -0.5), (0.22, -0.8), (-0.2, -0.25), (0.2, -0.15), (-0.02, 0.1), (-0.05, -0.85),
                     (0.26, -0.42)):
            c.circle((x + s * q, y + s * v), 0.055 * s, fill=LEAF, color=None)


def tiger(c, x, y, s=1.0, width=0.8):
    """The face of a tiger from the front, about 2s wide."""
    coat = tint("rna", 0.4)

    def at(pts, side=1):
        return turned(pts, x, y, s, 0, side)
    for side in (1, -1):
        c.spline(oval(x + side * 0.62 * s, y + 0.66 * s, 0.26 * s, 0.26 * s), fill=coat, color="ink", width=width, closed=True)
        c.spline(oval(x + side * 0.62 * s, y + 0.64 * s, 0.13 * s, 0.14 * s), fill="white", color=None, closed=True)
    c.spline(at([(0.0, 0.82), (0.45, 0.76), (0.8, 0.45), (0.92, 0.0), (0.78, -0.42), (0.45, -0.75), (0.0, -0.9), (-0.45, -0.75),
                 (-0.78, -0.42), (-0.92, 0.0), (-0.8, 0.45), (-0.45, 0.76)]), fill=coat, color="ink", width=width, closed=True)
    c.spline(oval(x, y - 0.5 * s, 0.4 * s, 0.32 * s), fill="white", color=None, closed=True)
    for side in (1, -1):
        c.spline(oval(x + side * 0.38 * s, y + 0.16 * s, 0.2 * s, 0.17 * s), fill="white", color=None, closed=True)
        for stripe in ([(0.92, 0.12), (0.6, 0.02), (0.9, 0.0)], [(0.88, -0.2), (0.56, -0.2), (0.82, -0.32)],
                       [(0.74, -0.46), (0.46, -0.36), (0.62, -0.58)], [(0.78, 0.46), (0.5, 0.4), (0.68, 0.58)],
                       [(0.34, 0.78), (0.22, 0.48), (0.2, 0.8)]):
            c.polygon(at(stripe, side), fill="ink", color=None)
        c.circle((x + side * 0.36 * s, y + 0.1 * s), 0.1 * s, fill=tint("wall", 0.2), color="ink", width=width)
        c.circle((x + side * 0.36 * s, y + 0.1 * s), 0.045 * s, fill="ink", color=None)
        c.spline(at([(0.0, -0.46), (0.1, -0.6), (0.28, -0.58)], side), color="ink", width=width)
        for v in (-0.4, -0.5):
            c.path(at([(0.26, v), (0.72, v + 0.06 if v > -0.45 else v - 0.06)], side), color="muted", width=width * 0.6)
    c.polygon(at([(-0.06, 0.8), (0.06, 0.8), (0.0, 0.42)]), fill="ink", color=None)
    c.polygon(at([(-0.15, -0.24), (0.15, -0.24), (0.0, -0.42)]), fill=tint("signal", 0.4), color="ink", width=width)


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
