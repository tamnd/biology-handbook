"""F2, Chapter 6, fig:chapter-map. Five stops: the net of bonds (the cause), then the four surprises that follow
from it, in the order the chapter takes them."""

import math

from _f2_06 import CODE, strider, w, water_molecule
from _f2_kit import chapter_map as stops
from bhb.figlib import figure, tint


def net(c, col):
    pts = [(0, 0), (0.6, 0.45), (-0.6, 0.45), (0.6, -0.45), (-0.6, -0.45)]
    for p, a in zip(pts, (90, 60, 120, 92, 88)):
        c.segment((0, 0), p, color=col, width=1.2, dash="dotted")
        water_molecule(c, p, r=0.13, angle=a, color="ink")


def pot(c, col):
    c.polygon([(-0.6, 0.05), (0.2, 0.05), (0.2, -0.35), (-0.6, -0.35)], color=None, fill=tint("water", 0.5))
    c.polyline([(-0.6, 0.25), (-0.6, -0.35), (0.2, -0.35), (0.2, 0.25)], color=col, width=1.2)
    for x in (-0.45, -0.2, 0.05):
        c.spline([(x, -0.85), (x + 0.1, -0.7), (x, -0.45), (x - 0.1, -0.7)], closed=True, color=col, width=0.8)
    c.rounded_rect(0.48, -0.4, 0.64, 0.75, 0.08, color=col, width=0.9)
    c.circle((0.56, -0.5), 0.15, color=col, width=0.9, fill="ink")
    c.segment((0.56, -0.5), (0.56, -0.15), color=col, width=1.4)


def insect(c, col):
    strider(c, (0, -0.2), s=0.7, bed=0.5)


def ice(c, col):
    c.polygon([(-0.95, 0), (0.95, 0), (0.8, -0.55), (-0.8, -0.55)], color=None, fill=tint("water", 0.6))
    c.polygon([(-0.45, 0.12), (0.4, 0.2), (0.45, -0.4), (-0.42, -0.45)], color=col, width=1.1, fill="white")
    c.segment((-0.95, 0), (-0.45, 0), color="water", width=1.2)
    c.segment((0.42, 0), (0.95, 0), color="water", width=1.2)


def ion(c, col):
    c.circle((0, 0), 0.2, color=col, width=1.0)
    c.label((0, 0), "+", pos="center")
    for k in range(6):
        a = math.radians(60 * k)
        water_molecule(c, (0.55 * math.cos(a), 0.55 * math.sin(a)), r=0.12, angle=60 * k)


STOPS = [(r"A net\\of bonds", net), (r"Water holds\\heat", pot), (r"The skin\\of water", insect),
         (r"Ice that\\floats", ice), (r"The shell\\around an ion", ion)]


@figure("f2-06-chapter-map", size=(w(1), 1.6),
        alt="A path with five stops, left to right, each with a small icon. A net of bonds, several water molecules"
            " joined by dotted lines. Water holds heat, a flame under a pot with a small rise in a thermometer. The"
            " skin of water, an insect standing on a water surface. Ice that floats, a block of ice bobbing on water."
            " The shell around an ion, a central ion ringed by water molecules.")
def chapter_map(c):
    stops(c, STOPS, r=0.4)
