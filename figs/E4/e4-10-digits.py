"""E4, Chapter 10, fig:e4-10-digits (03-eight-fingers.md). The ends of four limbs, with the digits counted from the front side. Not at one scale."""

import math

import numpy as np

from _e4_10 import CODE, MANY, TWO, acanthostega, bone, finger, frame, oval, rod, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 1.95
TOP, NAME = 1.86, 0.44


def past(p, ang, far):
    a = math.radians(ang)
    return np.array(p) + far * np.array([math.sin(a), -math.cos(a)])


def fan(c, at, digits, width=0.5):
    """digits: base, direction, length, width, number of bones. Gives the places for the numbers, on the page."""
    spots = []
    for base, ang, long, wide, parts in digits:
        spots.append(at([past(finger(c, at, base, ang, long, wide, parts, width), ang, 0.44)])[0])
    return spots


@figure("e4-10-digits", size=(W, H), aspect="equal",
        alt="Four drawings of the ends of limbs in a row, not at one scale, with the digits numbered from the front side. Acanthostega, hand: 8 digits, the last one thin. Ichthyostega,"
            " foot: 7 digits, three small ones close together in front and four stout ones. Tulerpeton: 6 slender digits. Human hand: 5 digits.")
def digits(c):
    c.view(0, W, 0, H)
    # Acanthostega
    s = 0.168
    at = frame(0.84, TOP + 3.4 * s, s)
    tips = acanthostega(c, at, width=0.6, humerus=False)
    mid = np.array([0.15, -3.75])
    for k, p in enumerate(tips):
        d = (p - mid) / np.hypot(*(p - mid))
        say(c, *at([p + 0.55 * d])[0], str(k + 1))
    # Ichthyostega, foot
    at = frame(2.28, TOP, 0.178)
    small = [(oval(-0.95, -2.75, 0.28), 0), (oval(-0.25, -2.95, 0.3), 0), (oval(0.45, -2.85, 0.32), 0), (oval(1.15, -2.5, 0.34), 0), (oval(0.15, -2.2, 0.36), 0)]
    for b, _ in small:
        bone(c, at, b, MANY, 0.5)
    bone(c, at, rod((-0.5, 0.0), (-0.75, -2.2), 0.75, 0.85, 0.7), TWO, 0.6)
    bone(c, at, rod((0.6, 0.0), (0.85, -1.95), 0.65, 0.85, 0.75), TWO, 0.6)
    spots = fan(c, at, [((-1.5, -2.75), -60, 1.35, 0.3, 3), ((-1.35, -3.1), -44, 1.6, 0.26, 3), ((-1.0, -3.4), -28, 1.8, 0.36, 3), ((-0.3, -3.5), -9, 2.1, 0.56, 3), ((0.5, -3.45), 10, 2.15, 0.56, 3),
                        ((1.25, -3.1), 30, 2.1, 0.54, 3), ((1.7, -2.5), 52, 1.9, 0.5, 3)])
    for k, p in enumerate(spots):
        say(c, *p, str(k + 1))
    # Tulerpeton
    at = frame(3.64, TOP, 0.176)
    for x, y, r in ((-0.75, -2.55, 0.24), (-0.2, -2.7, 0.25), (0.35, -2.6, 0.25), (0.85, -2.3, 0.24), (0.1, -2.1, 0.26)):
        bone(c, at, oval(x, y, r), MANY, 0.5)
    bone(c, at, rod((-0.4, 0.0), (-0.55, -2.1), 0.5, 0.65, 0.7), TWO, 0.6)
    bone(c, at, rod((0.45, 0.0), (0.7, -1.85), 0.45, 0.6, 0.75), TWO, 0.6)
    spots = fan(c, at, [((-1.05, -2.8), -46, 2.0, 0.3, 3), ((-0.7, -3.1), -26, 2.6, 0.32, 4), ((-0.15, -3.25), -8, 3.0, 0.32, 5), ((0.4, -3.15), 9, 3.0, 0.32, 5), ((0.9, -2.85), 27, 2.6, 0.3, 4),
                        ((1.2, -2.4), 50, 1.7, 0.24, 3)])
    for k, p in enumerate(spots):
        say(c, *p, str(k + 1))
    # a human hand
    at = frame(4.74, TOP, 0.178)
    for x, y in ((-0.72, -2.2), (-0.25, -2.08), (0.22, -2.1), (0.66, -2.2), (-0.7, -2.66), (-0.24, -2.58), (0.22, -2.6), (0.64, -2.68)):
        bone(c, at, oval(x, y, 0.21), MANY, 0.45)
    bone(c, at, rod((-0.45, 0.0), (-0.5, -1.85), 0.4, 0.7, 0.75), TWO, 0.6)
    bone(c, at, rod((0.35, 0.0), (0.45, -1.8), 0.45, 0.4, 0.75), TWO, 0.6)
    spots = fan(c, at, [((-1.0, -2.75), -42, 2.0, 0.34, 3), ((-0.6, -2.95), -11, 3.45, 0.32, 4), ((-0.18, -2.95), -2, 3.75, 0.32, 4), ((0.25, -2.95), 7, 3.5, 0.3, 4), ((0.65, -2.95), 18, 2.85, 0.27, 4)])
    for k, p in enumerate(spots):
        say(c, *p, str(k + 1))
    for x, a, b in ((0.88, "\\textit{Acanthostega}", "hand: 8"), (2.32, "\\textit{Ichthyostega}", "foot: 7"), (3.66, "\\textit{Tulerpeton}", "limb: 6"), (4.74, "human", "hand: 5")):
        say(c, x, NAME - 0.12, [a, b])
