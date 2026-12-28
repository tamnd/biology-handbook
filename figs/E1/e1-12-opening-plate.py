"""E1, Chapter 12, fig:e1-12-opening-plate (index.md). Two monkeyflowers and their visitors. Our own drawing, not to one
scale."""

import math

from _e1_12 import CODE, FAINT, GREY, PALE, WARM, ellipse, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint


def turned(x, y, s, turn, pts):
    a = math.radians(turn)
    return [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in pts]


def leaf(c, x, y, s, turn):
    c.spline(turned(x, y, s, turn, [(0, 0), (0.35, 0.2), (0.8, 0.2), (1.25, 0), (0.8, -0.2), (0.35, -0.2)]), closed=True,
             fill=PALE, width=0.8)
    c.path(turned(x, y, s, turn, [(0, 0), (1.1, 0)]), color="ink", width=0.5)


def open_flower(c, x, y):
    c.path([(x, y - 1.0), (x + 0.1, y - 2.2), (x - 0.05, y - 3.6)], color="ink", width=1.6)
    leaf(c, x + 0.08, y - 2.5, 1.25, 28)
    leaf(c, x + 0.05, y - 2.9, 1.25, 155)
    petal = [(-0.16, 0.2), (-0.5, 0.72), (-0.52, 1.18), (-0.2, 1.4), (0, 1.27), (0.2, 1.4), (0.52, 1.18), (0.5, 0.72),
             (0.16, 0.2)]
    for turn in (38, -38, 112, -112, 180):
        c.spline(turned(x, y, 1.12, turn, petal), closed=True, fill=FAINT, width=0.9)
        for d in (-0.16, 0, 0.16):
            c.path(turned(x, y, 1.12, turn, [(d * 0.7, 0.55), (d * 1.5, 1.02)]), color="muted", width=0.4)
    ellipse(c, x, y, 0.42, 0.36, fill="white", width=0.9)
    ellipse(c, x, y + 0.08, 0.22, 0.16, fill=GREY, width=0.6)
    for d in (-0.17, 0.17):
        c.path([(x + d * 0.7, y - 0.12), (x + d, y - 0.75)], color="ink", width=2.0)
        for k in range(5):
            yy = y - 0.2 - 0.12 * k
            c.segment((x + d - 0.08, yy + 0.04), (x + d + 0.08, yy - 0.02), color="ink", width=0.5)


def bee(c, x, y, s):
    ellipse(c, x - 0.1 * s, y + 0.62 * s, 0.62 * s, 0.24 * s, 118, fill="white", width=0.7)
    ellipse(c, x + 0.22 * s, y + 0.56 * s, 0.5 * s, 0.2 * s, 70, fill="white", width=0.7)
    ellipse(c, x - 0.5 * s, y - 0.08 * s, 0.68 * s, 0.42 * s, 12, fill=GREY, width=0.9)
    for d in (-0.85, -0.58, -0.3):
        c.path([(x + d * s, y + (0.27 + 0.1 * (d + 0.6)) * s), (x + (d - 0.06) * s, y - 0.08 * s),
                (x + (d + 0.02) * s, y - 0.42 * s)], color="ink", width=2.2)
    ellipse(c, x + 0.22 * s, y + 0.06 * s, 0.4 * s, 0.38 * s, 0, fill=PALE, width=0.9)
    ellipse(c, x + 0.68 * s, y - 0.02 * s, 0.22 * s, 0.25 * s, 0, fill=GREY, width=0.9)
    c.circle((x + 0.74 * s, y + 0.04 * s), 0.05 * s, fill="ink", color=None)
    for d, e in ((0.05, -0.62), (0.28, -0.66), (-0.2, -0.64)):
        c.path([(x + d * s, y - 0.3 * s), (x + (d + 0.12) * s, y - 0.48 * s), (x + d * s, y + e * s)], color="ink",
               width=0.8)
    for d in (0.16, 0.02):
        c.path([(x + 0.76 * s, y + 0.18 * s), (x + 0.92 * s, y + (0.32 + d) * s), (x + 1.06 * s, y + (0.26 + d) * s)],
               color="ink", width=0.7)


def tube_flower(c, x, y):
    """A narrow flower from the side; its mouth looks to the right and lies at (x + 1.5, y)."""
    c.path([(x - 0.9, y - 0.1), (x - 1.5, y - 0.45), (x - 1.6, y - 1.6), (x - 1.45, y - 3.6)], color="ink", width=1.6)
    leaf(c, x - 1.57, y - 2.2, 1.2, 18)
    leaf(c, x - 1.52, y - 2.7, 1.1, 158)
    c.spline([(x - 0.2, y + 0.2), (x + 0.9, y + 0.3), (x + 1.55, y + 0.38), (x + 1.55, y - 0.36), (x + 0.9, y - 0.3),
              (x - 0.2, y - 0.2)], closed=True, fill=WARM, width=0.9)
    # petals bent back
    c.spline([(x + 1.45, y + 0.34), (x + 1.75, y + 0.75), (x + 1.35, y + 1.25), (x + 0.75, y + 1.3), (x + 0.95, y + 0.85),
              (x + 1.15, y + 0.4)], closed=True, fill=WARM, width=0.9)
    c.spline([(x + 1.45, y - 0.32), (x + 1.75, y - 0.75), (x + 1.3, y - 1.25), (x + 0.65, y - 1.2), (x + 0.9, y - 0.8),
              (x + 1.12, y - 0.36)], closed=True, fill=WARM, width=0.9)
    c.spline([(x + 1.5, y - 0.05), (x + 1.55, y - 0.4), (x + 1.2, y - 0.75), (x + 0.75, y - 0.72), (x + 0.95, y - 0.35),
              (x + 1.2, y - 0.1)], closed=True, fill=tint("accent", 0.45), width=0.9)
    c.spline([(x - 1.0, y + 0.08), (x - 0.5, y + 0.32), (x + 0.2, y + 0.34), (x + 0.45, y + 0.12), (x + 0.3, y),
              (x + 0.45, y - 0.14), (x + 0.2, y - 0.32), (x - 0.5, y - 0.3), (x - 1.0, y - 0.18)], closed=True,
             fill=PALE, width=0.9)
    for d in (0.0, 0.11, 0.22):
        c.path([(x + 1.5, y + 0.14 + 0.3 * d), (x + 2.0, y + 0.28 + d), (x + 2.32, y + 0.2 + d)], color="ink", width=0.8)
        ellipse(c, x + 2.38, y + 0.18 + d, 0.09, 0.05, 60, fill="ink", width=0.4)


def hummingbird(c, x, y, s):
    """A bird that hovers and looks to the left; the tip of its bill is at (x, y)."""
    def at(pts):
        return [(x + s * a, y + s * b) for a, b in pts]
    c.spline(at([(1.75, 0.3), (2.0, 1.0), (2.6, 1.75), (3.35, 2.15), (3.2, 1.5), (2.95, 0.9), (2.5, 0.2)]), closed=True,
             fill=PALE, width=0.8)
    c.polygon(at([(2.6, -1.05), (3.0, -2.0), (3.25, -1.85), (3.45, -1.95), (3.4, -1.65), (2.95, -0.8)]), fill=GREY,
              width=0.8)
    c.spline(at([(1.05, 0.3), (1.35, 0.46), (1.62, 0.32), (2.0, 0.2), (2.7, -0.2), (3.0, -0.85), (2.75, -1.1),
                 (2.2, -0.95), (1.7, -0.5), (1.45, -0.12), (1.12, 0.0)]), closed=True, fill=PALE, width=0.9)
    c.spline(at([(1.05, 0.3), (1.35, 0.46), (1.62, 0.32), (1.68, 0.05), (1.45, -0.12), (1.12, 0.0), (1.0, 0.14)]),
             closed=True, fill=tint("accent", 0.35), width=0.9)
    c.path(at([(1.02, 0.18), (0.5, 0.08), (0.0, 0.0)]), color="ink", width=1.8)
    c.circle(at([(1.3, 0.24)])[0], 0.07 * s, fill="ink", color="white", width=0.5)
    c.spline(at([(1.8, 0.1), (2.3, 0.85), (3.05, 1.35), (3.75, 1.45), (3.4, 0.95), (2.9, 0.35), (2.35, -0.25)]),
             closed=True, fill=GREY, width=0.9)
    for a, b in (((2.15, 0.2), (3.2, 1.2)), ((2.3, 0.05), (3.1, 0.85))):
        c.path(at([a, b]), color="ink", width=0.5)


@figure("e1-12-opening-plate", size=(w(1), 8.0 / 2.54), aspect="equal",
        alt="A drawing of two flowers side by side. On the left a wide flower with five spread petals and two hairy"
            " stripes in its throat, with a bumblebee that flies towards it. On the right a narrow tube-shaped flower"
            " with petals bent back and long stamens that stick out, with a hummingbird that hovers in front of it and"
            " holds its long bill towards the tube. Words name the purple monkeyflower and the bumblebee, and the"
            " scarlet monkeyflower and Anna's hummingbird.")
def opening_plate(c):
    sheet(c, 13.4, 8.0)
    open_flower(c, 4.1, 5.0)
    bee(c, 1.15, 6.3, 0.82)
    words(c, 1.2, 5.35, "bumblebee")
    words(c, 3.6, 0.95, r"\textit{Mimulus lewisii}")
    words(c, 3.6, 0.45, "purple monkeyflower")
    tube_flower(c, 8.1, 4.6)
    hummingbird(c, 10.15, 4.45, 0.84)
    words(c, 11.4, 2.2, "Anna's hummingbird")
    words(c, 8.15, 0.95, r"\textit{Mimulus cardinalis}")
    words(c, 8.15, 0.45, "scarlet monkeyflower")
