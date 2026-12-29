"""A2, Chapter 12, fig:a2-12-opening-plate. A house at night cut open, three sleepers, and the air of each over the same ten seconds."""

import math

import numpy as np

from _a2_12 import FAINT, GREY, PALE, SOFT, breath, closed, line, oval, rect, say, w
from bhb.figlib import figure, tint

ALT = ("A house at night, drawn as if the front wall were gone. In three rooms three people sleep: a baby in a cot, a child in a small bed and a woman in a large bed. Above each bed a line rises and falls for each breath. "
       "Over the same ten seconds the baby has a little more than six small waves, the child nearly four middle ones, and the woman two large ones.")
W, H = w(1), 3.45
NIGHT = tint("ink", 0.22)
FLOOR, CEIL = 0.34, 2.42
ROOMS = (0.24, 1.72, 3.24, 5.05)            # the walls
TIME = 1.20                                 # inches for ten seconds
LITRE = 1.30                                # inches for one litre
SKINS = (tint("rna", 0.62), tint("membrane", 0.18), tint("membrane", 0.48))


def sleeper(c, x, y, s, long, skin, hair):
    """A sleeper on the back seen from the side, head at the left. (x, y) is the place of the neck on the mattress."""
    q = lambda pts: np.array([(x + s * a, y + s * b) for a, b in pts])
    if hair != "baby":                       # a baby sleeps without a pillow
        c.polygon(q(closed((-0.32, 0.00), (0.02, 0.00), (0.05, 0.05), (-0.02, 0.09), (-0.28, 0.10), (-0.35, 0.05))), fill="white", color="ink", width=0.8)
    c.polygon(q(closed((-0.235, 0.10), (-0.21, 0.20), (-0.13, 0.245), (-0.05, 0.215), (-0.035, 0.15), (-0.06, 0.09), (-0.15, 0.065))), fill=skin, color="ink", width=0.9)
    if hair == "baby":
        line(c, *q([(-0.225, 0.17), (-0.21, 0.205), (-0.18, 0.23)]), width=0.9)
    elif hair == "short":
        c.polygon(q(closed((-0.25, 0.10), (-0.235, 0.20), (-0.17, 0.255), (-0.12, 0.25), (-0.17, 0.20), (-0.185, 0.13), (-0.17, 0.07), (-0.21, 0.07))), fill="ink", color="ink", width=0.6)
    else:
        c.polygon(q(closed((-0.30, 0.07), (-0.265, 0.18), (-0.18, 0.262), (-0.12, 0.25), (-0.17, 0.19), (-0.17, 0.12), (-0.11, 0.075), (-0.20, 0.05))), fill="ink", color="ink", width=0.6)
    line(c, *q([(-0.115, 0.185), (-0.10, 0.176), (-0.085, 0.187)]), width=0.8)                # the closed eye
    line(c, *q([(-0.052, 0.135), (-0.070, 0.130)]), width=0.8)
    return q


def blanket(c, x, y, s, long, fill):
    top = [(x - 0.05 * s, y + 0.02), (x - 0.03 * s, y + 0.19 * s), (x + 0.12 * s, y + 0.27 * s), (x + 0.45 * long, y + 0.21 * s), (x + 0.80 * long, y + 0.16 * s), (x + 0.96 * long, y + 0.23 * s), (x + long + 0.03 * s, y + 0.13 * s), (x + long + 0.05 * s, y - 0.03)]
    c.polygon(np.vstack([closed_line(top), [(x - 0.05 * s, y - 0.03)]]), fill=fill, color="ink", width=1.0)
    line(c, (x + 0.02 * s, y + 0.03), (x + 0.05 * s, y + 0.18 * s), (x + 0.12 * s, y + 0.26 * s), width=0.7)
    for a in (0.36, 0.62):
        line(c, (x + a * long, y + 0.02), (x + (a + 0.02) * long, y + 0.10 * s), (x + (a - 0.02) * long, y + 0.16 * s), width=0.5)


def closed_line(pts):
    from bhb.figlib.bio import shape as sh
    return sh.spline(pts, 8)


def trace(c, x, y, rate, size):
    """Ten seconds of breath, drawn on the wall. y is the level after a breath out."""
    n = rate * 10 / 60
    t = np.linspace(0, 1, 600)
    c.path([(x + TIME * u, y + LITRE * size * breath(u * n)) for u in t], color="accent", width=1.8)


def window(c, x, y):
    rect(c, x - 0.17, y - 0.17, x + 0.17, y + 0.17, fill=NIGHT, width=1.0)
    c.path([(x, y - 0.17), (x, y + 0.17)], color="white", width=1.0)
    c.path([(x - 0.17, y), (x + 0.17, y)], color="white", width=1.0)


@figure("a2-12-opening-plate", size=(W, H), alt=ALT)
def plate(c):
    c.view(0, W, 0, H)
    c.scale_for = lambda width, height: (2.54, 2.54)
    rect(c, 0.0, 0.0, W, H, fill=NIGHT, color=None)
    # the moon and some stars
    c.circle((4.72, 3.08), 0.15, fill="white", color=None)
    c.circle((4.655, 3.115), 0.135, fill=NIGHT, color=None)
    for x, y in ((0.30, 3.10), (0.72, 3.28), (0.95, 2.93), (4.15, 3.22), (3.95, 2.98), (5.10, 2.82), (0.14, 2.72)):
        c.circle((x, y), 0.013, fill="white", color=None)
    # the house
    rect(c, 0.0, 0.0, W, 0.20, fill=GREY, color=None)
    rect(c, 3.62, 2.86, 3.86, 3.28, fill=GREY, width=1.1)
    c.polygon([(0.02, CEIL + 0.06), (2.62, H - 0.10), (5.27, CEIL + 0.06)], fill=SOFT, color="ink", width=1.2)
    window(c, 2.62, 2.80)
    rect(c, ROOMS[0] - 0.07, FLOOR - 0.10, ROOMS[-1] + 0.07, CEIL + 0.08, fill=PALE, width=1.2)
    for a, b in zip(ROOMS, ROOMS[1:], strict=False):
        rect(c, a + 0.03, FLOOR, b - 0.03, CEIL, fill="white", width=0.9)
    # the beds
    y = FLOOR + 0.30
    # a cot
    a, b = 0.55, 1.40
    for x in (a, b):
        c.path([(x, FLOOR), (x, y + 0.36)], width=2.2)
    rect(c, a, y - 0.07, b, y, fill="white", width=0.9)
    sleeper(c, 0.87, y - 0.03, 0.62, 0.40, SKINS[0], "baby")
    blanket(c, 0.87, y, 0.62, 0.42, SOFT)
    for x in np.linspace(a + 0.10, b - 0.10, 7):
        c.path([(x, y - 0.05), (x, y + 0.33)], width=0.7)
    c.path([(a, y + 0.34), (b, y + 0.34)], width=1.6)
    # a small bed
    a, b = 1.90, 3.06
    c.path([(a, FLOOR), (a, y + 0.32)], width=2.2)
    c.path([(b, FLOOR), (b, y + 0.20)], width=2.2)
    rect(c, a, y - 0.09, b, y, fill="white", width=0.9)
    sleeper(c, 2.21, y, 0.84, 0.75, SKINS[1], "short")
    blanket(c, 2.21, y, 0.84, 0.75, SOFT)
    # a large bed
    a, b = 3.40, 4.90
    c.path([(a, FLOOR), (a, y + 0.42)], width=2.6)
    c.path([(b, FLOOR), (b, y + 0.24)], width=2.6)
    rect(c, a, y - 0.11, b, y, fill="white", width=0.9)
    sleeper(c, 3.80, y, 1.0, 1.02, SKINS[2], "long")
    blanket(c, 3.80, y, 1.0, 1.02, SOFT)
    # the breath
    base = 1.30
    for (a, b), rate, size, who in zip(zip(ROOMS, ROOMS[1:], strict=False), (38, 23, 12), (0.039, 0.17, 0.44), ("baby, 3 months", "child, 5 years", "woman"), strict=True):
        x = (a + b) / 2 - TIME / 2
        trace(c, x, base, rate, size)
        say(c, (a + b) / 2, 2.24, who)
    x = (ROOMS[0] + ROOMS[1]) / 2 - TIME / 2
    c.path([(x, base - 0.09), (x + TIME, base - 0.09)], width=0.8, arrow="<->")
    say(c, x + TIME / 2, base - 0.21, "10 s")
    x = (ROOMS[2] + ROOMS[3]) / 2 + TIME / 2 + 0.10
    c.path([(x, base), (x, base + 0.5 * LITRE)], width=0.8, arrow="<->")
    say(c, x + 0.02, base + 0.78, "0.5 L")
