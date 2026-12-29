"""M2, Chapter 3, fig:m2-03-chapter-map. The seven stops of the chapter under the small map of the volume."""

import math

from _m2_03 import BLUE, ENZ, RED, chapter_map, inch, metabolic_map, square
from bhb.figlib import figure, tint


def atom(p, col):
    p.circle((0, 0), 0.10, fill=tint("ink", 0.75), color="ink", width=0.8)
    p.label((0, 0), r"\mathrm{C}", pos="center")
    for k in range(6):
        a = math.radians(90 + 60 * k)
        p.point((0.19 * math.cos(a), 0.19 * math.sin(a)), color="ink", r=1.5)


def ring(p, col):
    q = [(0.15 * math.sin(math.radians(60 * k)), -0.04 + 0.15 * math.cos(math.radians(60 * k))) for k in range(6)]
    p.path(q, closed=True, color="ink", width=1.2)
    p.path([(0, 0.11), (0, 0.16)], color=RED, width=1.2)
    p.circle((0, 0.20), 0.045, fill=RED, color=RED, width=0.5)


def ladder(p, col):
    for x in (-0.10, 0.10):
        p.path([(x, -0.22), (x, 0.22)], color="ink", width=1.2)
    for y in (-0.15, -0.05, 0.05, 0.15):
        p.path([(-0.10, y), (0.10, y)], color="ink", width=1.0)


def stair(p, col):
    p.path([(-0.21, 0.13), (-0.10, 0.13), (-0.10, 0.04), (0.01, 0.04), (0.01, -0.05), (0.12, -0.05), (0.12, -0.14), (0.21, -0.14)],
           color="ink", width=1.3)
    p.circle((-0.04, 0.085), 0.035, fill=RED, color=RED, width=0.5)


def gauge(p, col):
    q = [(0.23 * math.cos(math.radians(60 * k + 30)), 0.23 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
    p.path(q, closed=True, color=ENZ, width=0.9, fill=tint(ENZ, 0.8))
    p.arc((0, -0.05), 0.14, 0, 180, color="ink", width=1.1)
    p.path([(0, -0.05), (-0.08, 0.05)], color="ink", width=1.2)
    p.point((0, -0.05), color="ink", r=1.4)


def two(p, col):
    square(p, (-0.10, 0.0), full=False, r=0.075, word=None)
    square(p, (0.12, 0.0), cut=True, r=0.075, word=None)


def glass(p, col):
    b = [(0.075 * math.cos(math.radians(t)), -0.13 + 0.075 * math.sin(math.radians(t))) for t in range(180, 361, 15)]
    p.path([(-0.075, 0.04), *b, (0.075, 0.04)], closed=True, color=None, fill=BLUE)
    p.path([(-0.075, 0.20), *b, (0.075, 0.20)], color="ink", width=1.0)
    p.path([(-0.09, 0.19), (0.09, 0.19)], color="ink", width=2.8)


@figure("m2-03-chapter-map", size=(5.29, 2.3),
        alt="A row of seven round pictures joined by arrows: a carbon atom with small dots; a ring with a red hydrogen; a"
            " ladder; a staircase; a liver cell with a gauge; two squares, one with a cut corner; a tube with blue"
            " liquid. Above them the small map of metabolism, with the squares of the electron carriers lit.")
def draw(c):
    inch(c)
    chapter_map(c, [("food", atom), ("hydride", ring), ("ladder", ladder), ("small|steps", stair), ("living|cell", gauge),
                    ("two|pools", two), ("blue|dye", glass)], width=5.2)
    metabolic_map(c, lit=3, at=(1.52, 0.52), width=1.45)
