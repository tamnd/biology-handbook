"""F5, Chapter 9, fig:f5-09-chapter-map (index.md). The path of the chapter with its nine stops."""

import math

from _f5_09 import CODE, FIT, path_map, smooth, w  # noqa: F401
from bhb.figlib import figure


def shark(z):
    body = [(0.27, 0.0), (0.18, 0.06), (0.05, 0.085), (-0.1, 0.05), (-0.2, 0.015), (-0.26, 0.13), (-0.245, 0.0),
            (-0.265, -0.07), (-0.19, -0.02), (-0.05, -0.055), (0.1, -0.06), (0.2, -0.04)]
    z.polygon(smooth(body, 6), fill="white", color="ink", width=0.9)
    z.polygon([(0.06, 0.08), (-0.01, 0.2), (-0.04, 0.07)], fill="ink", color="ink", width=0.7)
    z.polygon([(0.07, -0.05), (-0.03, -0.15), (0.01, -0.055)], fill="ink", color="ink", width=0.7)
    z.dot((0.2, 0.02), r=0.9)


def boxes(z):
    for x in (-0.14, 0.14):
        z.path([(x - 0.085, -0.085), (x + 0.085, -0.085), (x + 0.085, 0.085), (x - 0.085, 0.085)], closed=True, width=0.9)
    for y, a, b in ((0.17, -0.14, 0.14), (-0.17, 0.14, -0.14)):
        z.path([(a, 0.6 * y), (a, y), (b, y), (b, 0.55 * y)], width=0.8, arrow="->")


def ring(r, q=1.0):
    return [(r * math.cos(t * math.pi / 20), q * r * math.sin(t * math.pi / 20)) for t in range(40)]


def rings(z):
    for r in (0.08, 0.15, 0.22):
        z.path(ring(r), closed=True, width=0.9)
    z.dot((0, 0), r=1.3)


def net(z):
    z.path([(-0.22, 0.17), (0.22, 0.17)], width=1.2)
    z.path([(-0.22, 0.17), (-0.17, -0.05), (0, -0.2), (0.17, -0.05), (0.22, 0.17)], width=0.9)
    for k in range(-1, 3):
        z.path([(0.11 * k, 0.17), (0.11 * k - 0.11, 0.04)] if k < 2 else [(0.2, 0.09), (0.11, 0.04)],
               width=0.5, color="muted")
        z.path([(-0.11 * k, 0.17), (-0.11 * k + 0.11, 0.04)] if k < 2 else [(-0.2, 0.09), (-0.11, 0.04)],
               width=0.5, color="muted")
    for k in (-1, 1):
        z.path([(0.11 * k, 0.04), (0, -0.09)], width=0.5, color="muted")
        z.path([(0, 0.04), (0.11 * k, -0.09)], width=0.5, color="muted")


def cat(z):
    face = [(0, 0.15), (0.12, 0.13), (0.17, 0.04), (0.2, -0.1), (0.1, -0.09), (0.06, -0.16), (0, -0.18), (-0.06, -0.16),
            (-0.1, -0.09), (-0.2, -0.1), (-0.17, 0.04), (-0.12, 0.13)]
    for s in (-1, 1):
        z.path([(0.06 * s, 0.14), (0.14 * s, 0.22), (0.16 * s, 0.09)], width=0.9)
        z.path([(0.14 * s, 0.22), (0.16 * s, 0.28)], width=1.5)
    z.polygon(smooth(face, 5), fill="white", color="ink", width=0.9)
    for s in (-1, 1):
        z.dot((0.065 * s, 0.04), r=1.1)
        z.path([(0, -0.07), (0.04 * s, -0.1)], width=0.6)
    z.polygon([(-0.025, -0.035), (0.025, -0.035), (0, -0.07)], fill="ink", color=None)


def full(z):
    z.path([(-0.2, 0.2), (-0.2, -0.18), (0.22, -0.18)], width=0.7)
    z.path([(-0.2 + 0.4 * k / 20, -0.18 + 0.4 * (k / 20) / (0.25 + k / 20)) for k in range(21)], width=1.2)
    z.path([(-0.2, 0.2), (0.22, 0.2)], width=0.6, dash="dashed", color="muted")


def slippers(z):
    for x, y, k in ((-0.05, 0.08, 1.0), (0.06, -0.12, 0.7)):
        pts = [(-0.2, 0.0), (-0.14, 0.06), (0.0, 0.065), (0.13, 0.05), (0.19, 0.0), (0.12, -0.055), (0.0, -0.04),
               (-0.13, -0.055)]
        z.polygon([(x + k * a, y + k * b) for a, b in smooth(pts, 6)], fill="white", color="ink", width=0.9)
        z.dot((x + 0.02 * k, y + 0.01 * k), r=1.5 * k)


def scales(z):
    for x, r in ((-0.23, 0.035), (-0.1, 0.07), (0.12, 0.13)):
        z.circle((x, 0), r, width=0.9)


def warning(z):
    s = FIT
    z.path([(0, 0.72 * s), (0.7 * s, -0.46 * s), (-0.7 * s, -0.46 * s)], width=1.1, closed=True)
    z.text((0, -0.12 * s), "!")


STOPS = [
    (shark, ["Sharks on", "the market"]),
    (boxes, ["Two", "equations"]),
    (rings, ["What", "stays"]),
    (net, ["Less", "fishing"]),
    (cat, ["Hares", "and lynx"]),
    (full, ["A full", "hunter"]),
    (slippers, ["Sharing", "one food"]),
    (scales, ["Across", "scales"]),
    (warning, ["Wrong", "ideas"]),
]


@figure("f5-09-chapter-map", size=(w(0.9), 2.3),
        alt="A path with nine stops in two rows, each with a small icon: a shark, two boxes with arrows, three rings, a"
            " fishing net, a lynx's head, a curve that levels off, two slipper-shaped cells, three circles, and a warning"
            " triangle.")
def chapter_map(c):
    path_map(c, STOPS)
