"""L1, Chapter 1, fig:l1-01-opening-plate. A pond beside a rice field in a cut, and three samples of its water, larger and
larger. In the circles 0.63 units are 1 mm, 0.05 mm and 0.005 mm."""

import math

from _l1_01 import CODE, GREEN, LEAF, SOIL, WATER, bend, fish, heron, oval, rice, turned, w, words  # noqa: F401
from bhb.figlib import figure, tint

BAR = 0.63
Y = 1.78       # the height of the middle of the circles
R = 0.98


def water_flea(c, x, y, s):
    """A water flea from the side, 2s long, with its head at the upper left."""
    def at(pts):
        return turned(pts, x, y, s)
    shell = [(-0.3, 0.98), (-0.6, 0.86), (-0.68, 0.62), (-0.52, 0.48), (-0.62, 0.1), (-0.5, -0.4), (-0.12, -0.72),
             (0.2, -1.05), (0.24, -0.72), (0.5, -0.3), (0.56, 0.15), (0.38, 0.6), (0.05, 0.9)]
    for tip, side in (((0.95, 0.95), (0.55, 1.05)), ((1.05, 0.62), (0.7, 0.62))):
        c.spline(at(bend((-0.12, 0.62), side, tip, 6)), color="ink", width=1.0)
    c.path(at([(0.78, 0.92), (0.95, 1.12)]), color="ink", width=0.6)
    c.path(at([(0.85, 0.62), (1.05, 0.42)]), color="ink", width=0.6)
    c.spline(at(shell), color="ink", width=0.9, closed=True, fill=tint("membrane", 0.8))
    c.spline(at([(-0.42, 0.55), (-0.22, 0.2), (-0.2, -0.25), (0.05, -0.5)]), color=LEAF, width=2.6)
    c.circle(at([(-0.44, 0.78)])[0], 0.1 * s, fill="ink", color=None)
    for q, v in ((0.22, 0.2), (0.32, -0.08), (0.16, -0.12)):
        c.circle(at([(q, v)])[0], 0.13 * s, fill=tint("accent", 0.6), color="ink", width=0.5)


def alga(c, x, y):
    for k in range(6):
        t = math.radians(24)
        q = (k - 2.5) * 0.265
        px, py = x + q * math.cos(t), y + q * math.sin(t) 
        c.polygon(turned([(-0.13, -0.11), (0.13, -0.11), (0.13, 0.11), (-0.13, 0.11)], px, py, 1.0, 24), fill=GREEN,
                  color="ink", width=0.7)
        c.circle((px, py), 0.045, fill=LEAF, color=None)


def rods(c, x, y):
    for q, v, t in ((-0.45, 0.4, 20), (0.1, 0.62, 100), (0.5, 0.3, 50), (-0.1, 0.1, -30), (-0.6, -0.1, 80), (0.35, -0.2, 10),
                    (-0.2, -0.45, 40), (0.68, -0.05, 120), (-0.35, 0.68, 150), (0.2, -0.68, -20)):
        ends = [(0.08 + 0.05 * math.cos(math.radians(a)), 0.05 * math.sin(math.radians(a))) for a in range(-90, 91, 30)]
        c.polygon(turned(ends + [(-p, -r) for p, r in ends], x + q, y + v, 1.0, t), fill=tint("accent", 0.45), color="ink",
                  width=0.6)


@figure("l1-01-opening-plate", size=(w(1), 3.58), aspect="equal",
        alt="A pond in a cut from the side. On the left a heron stands on long legs in shallow water. In the middle a fish"
            " swims under round floating leaves on stems. On the right the bank rises with rice plants. Three circles"
            " below show the water larger than life: a water flea with a scale bar of 1 millimetre, a chain of green"
            " algae with a bar of 0.05 millimetres, and rod-shaped bacteria with a bar of 0.005 millimetres.")
def opening_plate(c):
    top = 4.75
    bed = [(0.0, 5.05), (0.7, 4.85), (1.2, 4.5), (2.4, 4.4), (3.4, 3.8), (5.0, 3.42), (6.8, 3.5), (7.8, 4.1), (8.3, 4.95),
           (8.6, 5.15), (11.0, 5.15)]
    c.polygon([(0.85, top), (8.2, top), (7.8, 4.1), (6.8, 3.5), (5.0, 3.42), (3.4, 3.8), (2.4, 4.4), (1.2, 4.5)], fill=WATER,
              color=None)
    c.polygon(bed + [(11.0, 3.15), (0.0, 3.15)], fill=SOIL, color=None)
    c.path(bed, color="ink", width=1.0)
    c.path([(0.85, top), (8.2, top)], color=tint("water", 0.1), width=1.0)
    heron(c, 1.95, 4.42, 2.55)
    for x, a, foot in ((4.3, 0.42, 3.62), (5.35, 0.5, 3.42), (6.5, 0.45, 3.46)):
        c.spline(bend((x, top), (x + 0.2, 4.1), (x - 0.1, foot), 6), color=LEAF, width=0.9)
        c.spline(oval(x, top + 0.03, a, 0.07), color="ink", width=0.7, closed=True, fill=GREEN)
    fish(c, 4.93, 4.12, 0.38)
    for x in (8.85, 9.3, 9.75, 10.2):
        rice(c, x, 5.15, 0.95)
    xs = (1.75, 5.3, 8.85)
    c.path([(3.2, 4.3), (xs[0] - 0.62, Y + 0.76)], color="muted", width=0.6)
    c.path([(3.2, 4.3), (xs[0] + 0.86, Y + 0.47)], color="muted", width=0.6)
    c.circle((3.2, 4.32), 0.05, fill="ink", color=None)
    for x0, x1 in ((xs[0], xs[1]), (xs[1], xs[2])):
        p = (x0 + 0.72, Y - 0.42)
        c.path([p, (x1 - 0.7, Y + 0.68)], color="muted", width=0.6)
        c.path([p, (x1 - 0.7, Y - 0.68)], color="muted", width=0.6)
    for x, name, bar in zip(xs, ("water flea", "green algae", "bacteria"), ("1 mm", "0.05 mm", "0.005 mm")):
        c.circle((x, Y), R, fill=tint("water", 0.9), color="ink", width=1.0)
        words(c, x, Y - 1.25, name)
        c.segment((x - BAR - 0.05, Y - 1.62), (x - 0.05, Y - 1.62), color="ink", width=1.8)
        words(c, x + 0.02, Y - 1.62, bar, pos="right", gap=2)
    for x0 in xs[:2]:
        c.circle((x0 + 0.72, Y - 0.42), 0.04, fill="ink", color=None)
    water_flea(c, xs[0] - 0.05, Y, 0.62)
    alga(c, xs[1], Y)
    rods(c, xs[2], Y)
