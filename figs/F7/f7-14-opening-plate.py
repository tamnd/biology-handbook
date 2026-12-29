"""F7, Chapter 14, fig:f7-14-opening-plate. A needle under high voltage, drops that shrink, and a protein that flies."""

import math

import numpy as np
from _f7_14 import CODE, PALE, SHADE, WET, inch, lines, plus, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 2.75
MID = 1.45


def knot(c, x, y, r, seed, charges=0):
    """A folded protein: one long line in a lump."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 2 * math.pi, 70)
    a, b, d = rng.uniform(0, 6.28, 3)
    px = x + r * (0.72 * np.sin(2 * t + a) + 0.36 * np.sin(5 * t + d))
    py = y + r * (0.72 * np.cos(3 * t + b) + 0.30 * np.cos(4 * t + a))
    c.spline(list(zip(px, py, strict=True)), closed=True, color="accent", width=1.1)
    for k in range(charges):
        w = 2 * math.pi * (k + 0.5) / charges
        plus(c, x + 1.42 * r * math.cos(w), y + 1.42 * r * math.sin(w), 0.032)


def drop(c, x, y, r, charges, seed, empty=0):
    c.circle((x, y), r, fill=WET, color="water", width=0.9)
    if seed is not None:
        knot(c, x, y, min(0.105, 0.6 * r), seed)
    for k in range(charges):
        w = 2 * math.pi * k / charges + 0.3
        plus(c, x + (r - 0.05) * math.cos(w), y + (r - 0.05) * math.sin(w), 0.026)


@figure(
    "f7-14-opening-plate",
    size=(W, H),
    alt=(
        "From left to right: a thin needle under high voltage ends in a cone of liquid. Drops leave its tip. They hold a knotted thread, a protein, and carry plus signs. "
        "The drops get smaller from left to right, with the plus signs closer together. The last thing before a small hole in a wall is the bare protein with six plus signs and no water. "
        "Behind the wall is empty space, and the protein flies on there."
    ))
def opening(c):
    inch(c, W, H)
    # the needle and its cone
    c.polygon([(0.0, MID + 0.14), (0.95, MID + 0.14), (0.95, MID - 0.14), (0.0, MID - 0.14)], fill=WET, color=None, layer=BACK)
    for s in (1, -1):
        c.path([(0.0, MID + 0.14 * s), (0.95, MID + 0.14 * s)], width=2.0)
    c.path([(0.95, MID + 0.13), (1.25, MID), (0.95, MID - 0.13)], fill=WET, color="water", width=0.9)
    for x in (0.2, 0.45, 0.7):
        plus(c, x, MID + 0.07, 0.03)
    c.segment((0.35, MID + 0.15), (0.35, MID + 0.52), width=0.9)
    lines(c, (0.0, MID + 0.76), "high|voltage", pos="right", align="left", gap=0)
    say(c, 0.0, MID - 0.36, "needle", pos="right")
    # the drops
    drop(c, 1.55, MID + 0.02, 0.23, 8, 3)
    drop(c, 2.1, MID + 0.27, 0.19, 8, 5)
    drop(c, 2.08, MID - 0.3, 0.15, 6, None)
    drop(c, 2.62, MID + 0.02, 0.15, 7, 8)
    drop(c, 2.62, MID - 0.44, 0.08, 3, None)
    drop(c, 2.66, MID + 0.46, 0.09, 3, None)
    knot(c, 3.32, MID, 0.125, 11, 6)
    for a, b in ((1.84, 2.36), (2.86, 3.02), (3.6, 3.76)):
        pass
    c.arrow((2.84, MID + 0.0), (3.06, MID), color="muted", width=1.2)
    c.arrow((3.58, MID), (3.98, MID), color="muted", width=1.2)
    lines(c, (2.1, 0.42), "drops that dry|and get smaller")
    lines(c, (3.32, 2.3), "the protein,|with no water")
    # the wall with its hole
    for y0, y1 in ((0.75, MID - 0.1), (MID + 0.1, 2.15)):
        c.polygon([(4.06, y0), (4.22, y0), (4.22, y1), (4.06, y1)], fill=SHADE, color="ink", width=0.9)
    lines(c, (4.14, 0.42), "a small|hole")
    knot(c, 4.72, MID, 0.125, 11, 6)
    c.arrow((5.0, MID), (5.28, MID), color="muted", width=1.2)
    lines(c, (4.8, 2.3), "empty|space")
