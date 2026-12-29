"""F5, Chapter 6, fig:f5-06-chapter-map. The path of the chapter in six stops, with the numbers of the sections."""

import math

from _f5_06 import CODE, clock, cup, disc, glass, leaf, stop_path, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A path with six numbered stops, each with a small picture: a cup with a dot, a curve that rises to a level, "
       "a small and a large clock, a leaf, a glass with a paper disc, and a steep step.")
W = w(0.95)


def one_cup(c, x, y):
    c.segment((x - 0.24, y - 0.16), (x + 0.24, y - 0.16), width=1.2)
    cup(c, x, y - 0.16, 90, s=0.12, full=True, width=1.2)


def settle(c, x, y):
    c.path([(x - 0.2, y + 0.2), (x - 0.2, y - 0.16), (x + 0.24, y - 0.16)], width=0.7)
    c.segment((x - 0.2, y + 0.13), (x + 0.24, y + 0.13), color="muted", width=0.6, dash="dashed")
    c.path([(x - 0.2 + 0.42 * t, y - 0.16 + 0.27 * (1 - math.exp(-4 * t))) for t in (i / 30 for i in range(31))],
           color="accent", width=1.3)


def clocks(c, x, y):
    clock(c, x - 0.16, y - 0.08, 0.09, hand=70)
    clock(c, x + 0.1, y + 0.02, 0.17, hand=70)


def in_leaf(c, x, y):
    leaf(c, x, y, 0.56)


def in_glass(c, x, y):
    glass(c, x, y - 0.21, 0.3, 0.42, 0.78)
    disc(c, x, y - 0.03, 0.085, bubbles=3)


def step(c, x, y):
    c.path([(x - 0.22, y + 0.2), (x - 0.22, y - 0.17), (x + 0.24, y - 0.17)], width=0.7)
    c.path([(x - 0.22 + 0.44 * t, y - 0.17 + 0.32 * t ** 9 / (0.5 ** 9 + t ** 9)) for t in (i / 60 for i in range(61))],
           color="accent", width=1.3)


STOPS = [
    (one_cup, "1", ["Binding", "at rest"]),
    (settle, "2", ["How fast", "it settles"]),
    (clocks, "3, 4", ["Two clocks,", "one curve"]),
    (in_leaf, "5", ["Where it", "fails"]),
    (in_glass, "6", ["A lab with", "yeast"]),
    (step, "7", ["Steeper", "curves"]),
]


@figure("f5-06-chapter-map", size=(W, 1.6), alt=ALT)
def chapter_map(c):
    c.view(0, W, -0.48, 1.08)
    stop_path(c, STOPS, W)
