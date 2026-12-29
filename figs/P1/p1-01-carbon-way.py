"""P1, Chapter 1, fig:p1-01-carbon-way (section 3). From the air into a stem, in the four steps of the mechanism."""

import numpy as np

from _p1_01 import STEM, WATER, YELLOW, YOUNG, box, chloroplast, co2, gas, h2o, lead, o2, ring, say, sh, sun, sweet, w, wet
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 3.55
X, Y = 1.29, 0.66
SKIN = tint("wall", 0.80)


def cell(c, x0, y0, x1, y1, r=0.05, fill=tint("plastid", 0.84), grains=()):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color="wall", width=1.3)
    for x, y in grains:
        c.polygon(sh.blob(0.042, 0.026, 0, n=16) + np.array([x, y]), fill="plastid", color=None)


def leaf_cut(c):
    """A leaf cut across, with one pore in its lower skin."""
    for k in range(9):
        x = -1.24 + 0.277 * k
        cell(c, x, 0.44, x + 0.265, 0.57, 0.03, fill=SKIN)
    for k in range(12):
        x = -1.24 + 0.2075 * k
        cell(c, x, 0.10, x + 0.185, 0.42, 0.07, grains=((x + 0.06, 0.17), (x + 0.13, 0.25), (x + 0.06, 0.33)))
    for x, y in ((-1.10, -0.06), (-0.72, 0.0), (-0.86, -0.20), (-0.46, -0.13), (0.40, -0.02), (0.72, -0.17), (0.98, -0.02), (1.12, -0.21), (0.44, -0.22)):
        c.polygon(sh.blob(0.145, 0.085, 0, n=30) + np.array([x, y]), fill=tint("plastid", 0.84), color="wall", width=1.3)
        for d in (-0.06, 0.05):
            c.polygon(sh.blob(0.038, 0.024, 0, n=16) + np.array([x + d, y + 0.02]), fill="plastid", color=None)
    for k in range(4):
        for m in (1, -1):
            x = m * (0.235 + 0.25 * k)
            cell(c, min(x, x + m * 0.24), -0.44, max(x, x + m * 0.24), -0.32, 0.03, fill=SKIN)
    for m in (1, -1):
        c.polygon(sh.place(sh.blob(0.105, 0.065, 0, n=30), (m * 0.135, -0.38), m * 62, 1), fill=YOUNG, color="plastid", width=1.0)
    gas(c, (0.0, -0.64), (0.0, -0.10))
    gas(c, (0.0, -0.08), (-0.13, 0.07))
    say(c, 0.86, -0.565, "carbon dioxide")
    co2(c, 0.19, -0.565, 0.045)
    say(c, -0.72, -0.565, "pore")
    lead(c, (-0.55, -0.54), (-0.22, -0.42))


def green_cell(c):
    c.rounded_rect(-0.42, -0.55, 1.18, 0.56, 0.20, fill=tint("plastid", 0.88), color="wall", width=2.6)
    c.rounded_rect(-0.06, -0.27, 0.82, 0.28, 0.16, fill=WATER, color="water", width=0.8)
    for x, y, a in ((-0.24, 0.02, 90), (0.02, 0.41, 5), (0.44, 0.42, 0), (0.85, 0.39, -20), (1.00, 0.0, 90), (0.86, -0.39, 15), (0.44, -0.41, 0), (0.02, -0.41, -8)):
        chloroplast(c, x, y, 0.155, a)
    co2(c, -1.10, 0.02, 0.055)
    gas(c, (-0.94, 0.02), (-0.36, 0.02))
    say(c, -0.88, 0.42, "air space")
    say(c, 0.38, 0.005, "green cell")


def green_body(c):
    chloroplast(c, 0.0, -0.05, 0.60, detail=True)
    sun(c, -0.62, 0.50, 0.075, rays=10)
    c.arrow((-0.48, 0.40), (-0.33, 0.25), color=tint("rna", 0.20), width=1.6)
    say(c, -0.42, 0.52, "light", pos="right")
    co2(c, -1.10, 0.09, 0.045)
    gas(c, (-0.95, 0.09), (-0.60, 0.04))
    h2o(c, -1.10, -0.20, 0.050)
    wet(c, (-0.98, -0.21), (-0.58, -0.17))
    say(c, -1.22, -0.50, "water", pos="right")
    lead(c, (-1.08, -0.41), (-1.09, -0.30))
    o2(c, 1.12, 0.09, 0.050)
    gas(c, (0.60, 0.04), (0.98, 0.09))
    say(c, 0.97, 0.34, "oxygen")
    ring(c, 1.12, -0.24, 0.085)
    sweet(c, (0.58, -0.17), (0.98, -0.24))
    say(c, 0.98, -0.50, "sugar")


def wall_cell(c):
    c.polygon([(-1.24, -0.56), (-0.70, -0.56), (-0.70, 0.56), (-1.24, 0.56)], fill=tint("plastid", 0.88), color=None)
    c.rounded_rect(-1.22, -0.56, -0.72, 0.56, 0.05, fill="white", color=STEM, width=3.6)
    lead(c, (-0.70, 0.10), (-0.36, 0.34))
    lead(c, (-0.70, 0.0), (-0.36, -0.52))
    box(c, -0.36, -0.52, 1.24, 0.34, fill=tint("wall", 0.90), color="wall", width=1.0)
    for y in (0.20, 0.0, -0.20):
        n = 7 if y > -0.1 else 4
        c.segment((-0.30, y), (-0.24 + 0.215 * (n - 0.6), y), color="wall", width=1.2)
        for k in range(n):
            ring(c, -0.22 + 0.215 * k, y, 0.085)
    sweet(c, (1.06, -0.42), (0.74, -0.24))
    ring(c, 1.12, -0.42, 0.085, fill="white")
    say(c, 0.36, -0.42, "sugar")
    say(c, 0.44, 0.48, "chains of the wall")


@figure("p1-01-carbon-way", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. a: a leaf cut across, with a pore in its lower skin; dashed arrows show carbon dioxide going in. b: one green cell with chloroplasts; a dashed "
            "arrow leads from the air space into a chloroplast. c: a chloroplast with light falling on it; carbon dioxide and water go in, sugar and oxygen come out. d: a "
            "stem cell whose wall is built of long parallel chains, each made of linked sugar rings, with an arrow from a sugar to the chain.")
def way(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-X, X, -Y, Y)
    leaf_cut(a)
    a.caption = "in through a pore"
    green_cell(b)
    b.caption = "into a green cell"
    green_body(d)
    d.caption = "into a sugar"
    wall_cell(e)
    e.caption = "into the wall"
