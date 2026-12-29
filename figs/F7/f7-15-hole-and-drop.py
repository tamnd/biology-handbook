"""F7, Chapter 15, fig:f7-15-hole-and-drop. The hole of Coulter with its current, and the charged drops of Fulwyler."""

import math

import numpy as np
from _f7_15 import CELL, CODE, GLASS, GLOW, SHADE, card, cell, head, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

SALT = "#DDEEF8"
DIPS = ((0.3, 1.0), (0.85, 1.0), (1.3, 1.9), (1.85, 1.0))  # place and depth: the third cell is about twice as large


@figure(
    "f7-15-hole-and-drop",
    size=(5.33, 3.3),
    alt=(
        "Two drawings. (a) Salt water on both sides of a wall with one small hole. Cells pass the hole one after another, and a "
        "current flows through it. Below, the current falls for a moment with each cell, and it falls about twice as far for the one "
        "large cell. (b) A jet breaks into drops. A drop with a green cell gets a charge and is pulled sideways between two "
        "plates into its own tube. The other drops fall straight down."
    ))
def hole(c):
    inch(c)
    # (a) the hole
    c.polygon([(0.1, 1.6), (2.35, 1.6), (2.35, 2.75), (0.1, 2.75)], fill=SALT, color=None, width=0)
    for y0, y1 in ((1.6, 2.06), (2.29, 2.75)):
        c.polygon([(1.14, y0), (1.31, y0), (1.31, y1), (1.14, y1)], fill=SHADE, color=GLASS, width=0.9)
    for x, y, r in ((0.3, 2.28, 0.075), (0.58, 2.1, 0.1), (0.9, 2.19, 0.075), (1.225, 2.175, 0.075), (1.6, 2.15, 0.075), (2.05, 2.24, 0.075)):
        cell(c, x, y, r, width=0.8)
    for s in (-1, 1):
        t = np.linspace(-1, 1, 41)
        c.path([(1.225 + 1.02 * u, 2.175 + s * (0.075 + 0.36 * abs(u) ** 1.7)) for u in t], color="energy", width=0.9, arrow="->")
    say(c, 0.55, 2.88, "current", color="energy")
    say(c, 1.86, 1.71, "salt water")
    c.segment((0.15, 0.42), (0.15, 1.3), width=0.9)
    c.segment((0.15, 0.42), (2.35, 0.42), width=0.9)
    pts = []
    for k in range(221):
        x = k / 100
        pts.append((0.15 + x, 1.16 - 0.3 * sum(d * math.exp(-((x - u) / 0.055) ** 2) for u, d in DIPS)))
    c.path(pts, color="energy", width=1.3)
    say(c, 1.95, 0.6, "large cell", pos="center")
    c.segment((1.56, 0.61), (1.5, 0.61), color="muted", width=0.7)
    say(c, 1.25, 0.26, "time")
    c.text((0.02, 0.86), r"\rotatebox{90}{\strut current}", box=(0.45, 1.6))
    head(c, 1.2, 0.0, "(a) a hole and a current")
    # (b) the drops
    x = 4.0
    c.polygon([(x - 0.2, 2.98), (x + 0.2, 2.98), (x + 0.07, 2.66), (x - 0.07, 2.66)], fill=SALT, color=GLASS, width=1.0)
    c.polygon([(x - 0.045, 2.66), (x + 0.045, 2.66), (x + 0.045, 2.2), (x - 0.045, 2.2)], fill=SALT, color=GLASS, width=0.7)
    c.arrow((3.02, 2.48), (4.7, 2.48), color="signal", width=1.2)
    say(c, 3.3, 2.62, "light beam")
    for y, f in ((2.08, None), (1.9, GLOW), (1.72, None)):
        c.circle((x, y), 0.07, fill=SALT, color=GLASS, width=0.8)
        if f:
            cell(c, x, y, 0.04, fill=f, width=0.6)
    for s, word in ((-1, "$-$"), (1, "$+$")):
        c.polygon([(x + s * 0.52 - 0.04, 1.0), (x + s * 0.52 + 0.04, 1.0), (x + s * 0.52 + 0.04, 1.62), (x + s * 0.52 - 0.04, 1.62)], fill=SHADE, color="ink", width=0.8)
        c.text((x + s * 0.72, 1.31), word)
    for u, y, f in ((0.07, 1.42, None), (0.2, 1.12, GLOW), (0.38, 0.82, GLOW)):
        c.circle((x + (u if f else 0), y), 0.07, fill=SALT, color=GLASS, width=0.8)
        if f:
            cell(c, x + u, y, 0.04, fill=f, width=0.6)
    for y in (1.16, 0.86):
        c.circle((x, y), 0.07, fill=SALT, color=GLASS, width=0.8)
    cell(c, x, 1.42, 0.04, width=0.6)
    for u, f in ((0.0, CELL), (0.5, GLOW)):
        c.path([(x + u - 0.12, 0.66), (x + u - 0.12, 0.35), (x + u - 0.07, 0.24), (x + u + 0.07, 0.24), (x + u + 0.12, 0.35), (x + u + 0.12, 0.66)], width=1.0)
        for du, dv in ((-0.04, 0.32), (0.05, 0.36), (0.0, 0.45)):
            cell(c, x + u + du, dv, 0.04, fill=f, width=0.6)
    lines(c, (3.02, 0.52), "drop without|a charge")
    c.segment((3.45, 0.52), (3.84, 0.52), color="muted", width=0.7)
    say(c, 4.98, 0.86, "charged")
    head(c, 4.0, 0.0, "(b) a drop is sorted")
