"""F5, Chapter 8, fig:f5-08-chapter-map (index.md). The path of the chapter with its eight stops."""

import math

from _f5_08 import CODE, FIT, blowfly, late_logistic, path_map, six, tube, w  # noqa: F401
from bhb.figlib import figure


def shower(z):
    z.path([(-0.22, -0.24), (-0.22, 0.17), (-0.16, 0.23), (0.02, 0.23), (0.08, 0.17)], width=1.0)
    z.polygon([(-0.02, 0.17), (0.18, 0.17), (0.22, 0.1), (-0.06, 0.1)], width=0.9)
    for k, x in enumerate((-0.03, 0.08, 0.19)):
        for y in (0.04, -0.08, -0.2):
            z.path([(x + 0.03 * (k - 1) * (0.1 - y), y), (x + 0.03 * (k - 1) * (0.17 - y), y - 0.06)], color="muted",
                   width=0.8)


def swing(z):
    ts, xs = late_logistic(1.8, 9.0)
    z.path([(-0.25, -0.05), (0.25, -0.05)], color="muted", width=0.6, dash="dashed")
    z.path([(-0.25 + 0.5 * t / 9, -0.2 + 0.15 * x) for t, x in zip(ts[::10], xs[::10])], width=1.0)


def fly(z):
    blowfly(z.c, *z.at((0.02, 0)), 0.5 * z.k, angle=35, width=0.45)


def loop(z):
    ring = [(0.17 * math.cos(math.radians(a)), 0.17 * math.sin(math.radians(a))) for a in range(0, 361, 10)]
    z.path(ring, width=1.1)
    spiral = [((0.02 + 0.15 * k / 40) * math.cos(0.3 * k), (0.02 + 0.15 * k / 40) * math.sin(0.3 * k)) for k in range(41)]
    z.path(spiral, width=0.7, color="muted")


def genes(z):
    for a in (90, 210, 330):
        z.circle((0.18 * math.cos(math.radians(a)), 0.18 * math.sin(math.radians(a))), 0.07, width=0.9)
    for a in (150, 270, 30):
        z.path([(0.18 * math.cos(math.radians(b)), 0.18 * math.sin(math.radians(b))) for b in range(a + 30, a - 31, -10)],
               width=0.8, color="muted")


def vial(z):
    tube(z.c, *z.at((0, -0.27)), 0.54 * z.k, width=0.8)


def scales(z):
    for y, n in ((0.14, 9), (0.0, 4), (-0.14, 1)):
        z.path([(-0.22 + 0.44 * k / 90, y + 0.05 * math.sin(2 * math.pi * n * k / 90)) for k in range(91)], width=0.8)


def warning(z):
    s = FIT
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!")


STOPS = [
    (shower, ["A shower", "that is late"]),
    (swing, ["A late", "brake"]),
    (fly, ["Blowflies", "in a cage"]),
    (loop, ["One loop", "for all starts"]),
    (genes, ["Three genes", "in a ring"]),
    (vial, ["A clock", "in a tube"]),
    (scales, ["Across", "scales"]),
    (warning, ["Wrong", "ideas"]),
]


@figure("f5-08-chapter-map", size=(w(0.9), 2.45),
        alt="A path with eight stops in two rows, each with a small icon: a shower head, a curve that swings, a fly, a"
            " closed loop, three circles in a ring, a small tube, three waves of different length, and a warning"
            " triangle.")
def chapter_map(c):
    path_map(c, STOPS)
