"""M2, Chapter 10, fig:m2-10-chapter-map. The seven stops of the chapter under the small map of the volume."""

from _m2_10 import CELL, CELL_EDGE, SUGAR, carbon, chapter_map, chromo, inch, metabolic_map, pod
from bhb.figlib import figure, tint


def beans(p, col):
    pod(p, 0, 0, 0.27, 28, 4)


def leaves(p, col):
    p.path([(-0.13, -0.17), (-0.13, 0.11)], color="ink", width=1.0)
    for y in (-0.17, -0.03, 0.11):
        carbon(p, (-0.13, y), r=0.06)
    carbon(p, (0.13, 0.10), 1, r=0.085, dark=True)


def piles(p, col):
    for x, n in ((-0.10, 5), (0.10, 3)):
        for k in range(n):
            p.rounded_rect(x - 0.075, -0.20 + 0.075 * k, x + 0.075, -0.14 + 0.075 * k, 0.02, fill=tint(SUGAR, 0.6), color=SUGAR, width=0.8)


def ways(p, col):
    for x, y in ((0, 0.23), (0.23, 0), (0, -0.23), (-0.23, 0)):
        p.arrow((0.25 * x, 0.25 * y), (x, y), color="ink", width=1.2)


def shield(p, col):
    p.circle((-0.05, 0.0), 0.19, fill=CELL, color=CELL_EDGE, width=1.0)
    p.spline([(0.02, 0.13), (0.12, 0.17), (0.22, 0.13), (0.22, -0.04), (0.12, -0.18), (0.02, -0.04)], closed=True, color="ink", width=0.9,
             fill=tint("ink", 0.75))


def ex(p, col):
    chromo(p, 0, 0, "X", marked=True, h=0.40)


def mosquito(p, col):
    p.spline([(-0.02, 0.05), (0.09, 0.02), (0.22, -0.10), (0.07, -0.03)], closed=True, color="ink", width=0.7, fill=tint("ink", 0.45))
    p.circle((-0.04, 0.045), 0.055, fill=tint("ink", 0.3), color="ink", width=0.7)
    p.circle((-0.12, 0.02), 0.032, fill=tint("ink", 0.3), color="ink", width=0.7)
    p.path([(-0.14, 0.0), (-0.21, -0.14)], color="ink", width=0.9)
    for a, b in (((0.0, 0.09), (0.16, 0.20)), ((-0.02, 0.09), (0.06, 0.24))):
        p.spline([a, ((a[0] + b[0]) / 2 + 0.04, (a[1] + b[1]) / 2 - 0.02), b, ((a[0] + b[0]) / 2 - 0.04, (a[1] + b[1]) / 2 + 0.03)],
                 closed=True, color="ink", width=0.6, fill=tint(SUGAR, 0.85))
    for x0, x1, x2 in ((-0.06, -0.14, -0.10), (-0.03, -0.02, -0.03), (0.0, 0.08, 0.06)):
        p.path([(x0, 0.0), (x1, -0.05), (x2, -0.19)], color="ink", width=0.7)


@figure("m2-10-chapter-map", size=(5.29, 2.3),
        alt="A row of seven round pictures joined by arrows: a bean pod; a carbon atom with the number one leaving a chain;"
            " two stacks of counters; four small arrows; a red blood cell with a shield; an X chromosome; a mosquito."
            " Above them the small map of metabolism, with the pentose phosphate path lit.")
def draw(c):
    inch(c)
    chapter_map(c, [("the|beans", beans), ("carbon 1|leaves", leaves), ("swaps", piles), ("four|ways", ways), ("the|shield", shield),
                    ("the X", ex), ("malaria", mosquito)], width=5.2)
    metabolic_map(c, lit=10, at=(1.52, 0.52), width=1.45)
