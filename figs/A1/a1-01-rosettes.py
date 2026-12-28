"""A1, Chapter 1, fig:a1-01-rosettes (06-the-nearest-living-relatives.md). The four tests with Salpingoeca rosetta, and below
a rosette of eight cells. Our own drawing; the numbers of cells in the dishes are made up."""

import random

import numpy as np

from _a1_01 import CODE, ball, collared, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
D = 0.52
Y = 2.95
DISHES = [(0.68, True, ["all", "bacteria"]), (1.99, False, ["after", "antibiotics"]), (3.3, False, ["one of 63", "others added"]),
          (4.61, True, ["\\textit{Algoriphagus}", "added"])]
SINGLE = [(-0.33, 0.12, 100), (-0.05, 0.36, 30), (0.3, 0.27, 60), (0.02, -0.02, 200), (0.36, -0.12, -40), (-0.26, -0.25, 230), (0.08, -0.37, 280)]
BESIDE = [(-0.38, -0.02, 170), (0.03, 0.38, 80), (0.37, 0.08, 20), (-0.12, -0.36, 250), (0.02, 0.0, 140)]


@figure("a1-01-rosettes", size=(W, H), aspect="equal",
        alt="Four dishes in a row. All bacteria: single cells and two balls. After antibiotics: single cells. One of 63 others added:"
            " single cells. Algoriphagus added: single cells and two balls. Below, a rosette of eight cells, collars outwards.")
def rosettes(c):
    c.view(0, W, 0, H)
    for x, balls, words in DISHES:
        c.circle((x, Y), D + 0.03, color="muted", width=1.2, fill=tint("water", 0.88), n=60)
        for dx, dy, a in (BESIDE if balls else SINGLE):
            dx, dy = 0.86 * dx, 0.86 * dy
            collared(c, x + dx, Y + dy, 0.085, angle=a, fingers=4, width=0.45, nucleus=False)
        if balls:
            for dx, dy in ((-0.22, 0.2), (0.2, -0.2)):
                ball(c, x + dx, Y + dy, 7, 0.062, 0.075, fingers=3, width=0.4, nucleus=False, tail=1.2)
        lines(c, x, Y - D - 0.16, words)
    ball(c, 2.65, 0.94, 8, 0.29, 0.31, fingers=6, width=0.8, tail=1.35)
    c.text((3.75, 1.32), "\\strut collars outside", pos="right", gap=0)
    c.segment((3.72, 1.32), (3.28, 1.18), color="muted", width=0.6)
    c.text((3.75, 0.5), "\\strut cells side by side", pos="right", gap=0)
    c.segment((3.72, 0.5), (2.92, 0.78), color="muted", width=0.6)
    c.text((1.55, 0.94), "\\strut one rosette", pos="left", gap=0)
