"""E1, Chapter 3, fig:e1-03-fin-to-limb. The skeletons of three front fins and limbs, placed by the age of their rocks.

Ages: Eusthenopteron about 385 and Acanthostega about 365 million years (darwin200), Tiktaalik about 375 million years
(daeschler2006, shubin2021). Schematic, from the shoulder down, the thumb side on the left, each at its own scale. Grey:
fin bones whose partner in a hand is not settled, and fin rays.
"""

import math

from _e1_03 import CODE, HAND, RADIUS, ULNA, UPPER, WRIST, bone, chain, pebble, swatch, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6
AX = 0.52


def at(age):
    return 0.42 + (390 - age) / 30 * 4.45


def rays(c, base, n=0.4):
    """Fin rays: fine lines from the points of base, each with its direction in degrees from straight down."""
    for x, y, a, k in base:
        r = math.radians(a)
        c.segment((x, y), (x + k * n * math.sin(r), y - k * n * math.cos(r)), color="muted", width=0.7)


def other(c, x, y, a, n, r):
    u = math.radians(a)
    bone(c, (x, y), (x + n * math.sin(u), y - n * math.cos(u)), r, color="muted", fill=tint("muted", 0.72))


def skin(c, x, t, pts):
    c.spline([(x + a, t - b) for a, b in pts], color="light", width=0.8, closed=True, fill="white")


def old_fin(c, x, t):
    skin(c, x, t, [(-0.12, -0.02), (-0.15, 0.4), (-0.30, 0.68), (-0.50, 0.95), (-0.42, 1.28), (-0.22, 1.52), (0.0, 1.64),
                   (0.22, 1.60), (0.42, 1.45), (0.60, 1.18), (0.64, 0.98), (0.40, 0.68), (0.19, 0.4), (0.12, -0.02)])
    fan = [(x - 0.20, t - 0.62), (x - 0.21, t - 0.76), (x - 0.21, t - 0.90), (x - 0.17, t - 1.02), (x - 0.11, t - 1.10),
           (x - 0.04, t - 1.16), (x + 0.04, t - 1.20), (x + 0.12, t - 1.20), (x + 0.20, t - 1.16), (x + 0.27, t - 1.08),
           (x + 0.32, t - 0.98), (x + 0.33, t - 0.86), (x + 0.30, t - 0.72)]
    rays(c, [(px, py, a, 1.0) for (px, py), a in zip(fan, (-42, -36, -29, -22, -15, -8, 0, 7, 15, 23, 31, 40, 48))], 0.42)
    bone(c, (x, t), (x + 0.02, t - 0.36), 0.085, 0.06, UPPER, end2=0.105)
    bone(c, (x - 0.07, t - 0.40), (x - 0.16, t - 0.98), 0.045, 0.036, RADIUS, end2=0.03)
    bone(c, (x + 0.09, t - 0.40), (x + 0.12, t - 0.62), 0.05, 0.042, ULNA, end2=0.06)
    bone(c, (x + 0.06, t - 0.67), (x + 0.02, t - 0.98), 0.03, 0.022, WRIST, end2=0.026)
    pebble(c, x + 0.17, t - 0.72, 0.05, 0.055)
    other(c, x + 0.14, t - 0.80, 0, 0.24, 0.024)
    other(c, x + 0.22, t - 0.79, 14, 0.13, 0.032)
    other(c, x + 0.27, t - 0.94, 16, 0.12, 0.022)


def tik_fin(c, x, t):
    skin(c, x, t, [(-0.14, -0.02), (-0.18, 0.38), (-0.30, 0.70), (-0.47, 0.93), (-0.42, 1.25), (-0.24, 1.50), (-0.02, 1.64),
                   (0.18, 1.62), (0.38, 1.50), (0.56, 1.26), (0.60, 1.0), (0.42, 0.74), (0.22, 0.38), (0.14, -0.02)])
    fan = [(x - 0.24, t - 0.70), (x - 0.25, t - 0.84), (x - 0.24, t - 0.98), (x - 0.21, t - 1.10), (x - 0.15, t - 1.20),
           (x - 0.07, t - 1.27), (x + 0.02, t - 1.31), (x + 0.11, t - 1.31), (x + 0.20, t - 1.27), (x + 0.28, t - 1.19),
           (x + 0.34, t - 1.08), (x + 0.36, t - 0.95), (x + 0.35, t - 0.82)]
    rays(c, [(px, py, a, 1.0) for (px, py), a in zip(fan, (-44, -37, -30, -23, -16, -9, -2, 6, 14, 22, 30, 38, 46))], 0.30)
    bone(c, (x, t), (x + 0.01, t - 0.38), 0.10, 0.085, UPPER, end2=0.14)
    bone(c, (x - 0.095, t - 0.42), (x - 0.15, t - 0.80), 0.055, 0.04, RADIUS, end2=0.045)
    bone(c, (x + 0.10, t - 0.42), (x + 0.125, t - 0.70), 0.055, 0.04, ULNA, end2=0.06)
    bone(c, (x + 0.055, t - 0.74), (x + 0.01, t - 0.95), 0.036, 0.028, WRIST, end2=0.036)
    pebble(c, x + 0.175, t - 0.795, 0.065, 0.055)
    for dx, dy, a, n, r in ((-0.09, 0.985, -14, 0.11, 0.024), (-0.02, 1.0, -5, 0.12, 0.024), (0.055, 1.0, 4, 0.12, 0.024),
                            (0.115, 0.88, 0, 0.13, 0.026), (0.185, 0.875, 10, 0.13, 0.026), (0.245, 0.85, 26, 0.12, 0.024),
                            (0.13, 1.04, 4, 0.10, 0.020), (0.22, 1.03, 14, 0.10, 0.020), (0.305, 0.98, 28, 0.08, 0.018),
                            (-0.12, 1.12, -18, 0.07, 0.018), (-0.03, 1.15, -5, 0.08, 0.018)):
        other(c, x + dx, t - dy, a, n, r)


def acan_limb(c, x, t):
    bone(c, (x, t), (x + 0.01, t - 0.42), 0.11, 0.07, UPPER, end2=0.15)
    bone(c, (x - 0.09, t - 0.46), (x - 0.12, t - 0.86), 0.05, 0.034, RADIUS, end2=0.055)
    bone(c, (x + 0.10, t - 0.46), (x + 0.125, t - 0.74), 0.055, 0.038, ULNA, end2=0.055)
    pebble(c, x + 0.02, t - 0.84, 0.042, 0.045)
    pebble(c, x + 0.135, t - 0.82, 0.05, 0.042)
    for k in range(8):
        a = -52 + 14.5 * k
        r = math.radians(a)
        o = (x + 0.03 + 0.27 * math.sin(r) * 1.0, t - 0.78 - 0.24 * math.cos(r))
        n = (0.6, 0.78, 0.92, 1.0, 1.0, 0.95, 0.85, 0.66)[k]
        chain(c, o, a, [0.17 * n, 0.12 * n, 0.09 * n], 0.028)


@figure("e1-03-fin-to-limb", size=(W, H), aspect="equal",
        alt="Three skeletons of front fins and limbs above a time line of rock ages from 390 to 360 million years ago. At "
            "385 is Eusthenopteron: an upper arm bone, a radius and an ulna, a few more bones, and a fan of fin rays. At "
            "375 is Tiktaalik: the same bones with a wrist and rows of small bones beyond it, still inside a fan of fin "
            "rays. At 365 is Acanthostega: the same arm bones, wrist bones and eight fingers, with no fin rays. A shaded "
            "band from 380 to 370 marks the find of 2004; the other two were known before.")
def fin_to_limb(c):
    c.view(0, W, 0.0, 3.56)
    c.polygon([(at(380), AX), (at(370), AX), (at(370), 3.04), (at(380), 3.04)], fill=tint("muted", 0.88), color=None, width=0)
    c.arrow((0.15, AX), (W - 0.08, AX), color="ink", width=1.0)
    for a in (390, 385, 380, 375, 370, 365, 360):
        c.tick((at(a), AX), (0, -1), 3.5)
        c.text((at(a), AX - 0.06), str(a), pos="below")
    c.text((W / 2, 0.12), "age of the rock, million years ago", pos="center")
    old_fin(c, at(385), 2.72)
    tik_fin(c, at(375), 2.72)
    acan_limb(c, at(365), 2.72)
    for name, a, when in (("Eusthenopteron", 385, "known before 2004"), ("Tiktaalik", 375, "found in 2004"),
                          ("Acanthostega", 365, "known before 2004")):
        c.text((at(a), 0.86), rf"\textit{{{name}}}", pos="center")
        c.segment((at(a), AX), (at(a), 0.74), color="ink", width=0.9)
        c.text((at(a), 2.91), when, pos="center")
    for name, col, x, y in (("upper arm bone", UPPER, 0.10, 3.46), ("radius", RADIUS, 1.95, 3.46), ("ulna", ULNA, 3.55, 3.46),
                            ("wrist bones", WRIST, 0.10, 3.23), ("finger bones", HAND, 1.95, 3.23),
                            ("other fin bones and rays", "muted", 3.55, 3.23)):
        swatch(c, x, y, col)
        c.text((x + 0.07, y), name, pos="right")
