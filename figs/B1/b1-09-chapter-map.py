"""B1, Chapter 9, fig:b1-09-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import math

import numpy as np

from _b1_09 import FAINT, GREY, cell, circle_dna, dish, head, ladder, loop, phage, ring, say, spots, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.84, 3.44), (3.66, W - 0.02)]


def genome(c, x, y):
    c.circle((x, y), 0.225, color="dna", width=2.6)
    for k in range(24):
        a = 2 * math.pi * k / 24
        c.segment((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)), (x + 0.20 * math.cos(a), y + 0.20 * math.sin(a)), color="ink", width=0.7)


def plates(c, x, y):
    dish(c, x - 0.38, y, 0.32, spots(2, 4))
    dish(c, x + 0.38, y, 0.32, spots(14, 5, 0.2))


def free(c, x, y):
    cell(c, x + 0.18, y, 0.80, 0.36)
    loop(c, ring(x + 0.22, y, 0.25, 0.11, lobes=7), width=0.8)
    ladder(c, (x - 0.68, y + 0.12), (x - 0.30, y + 0.05), rungs=7)


def virus(c, x, y):
    phage(c, x, y + 0.03, 0.50, 0, load="accent")


def touch(c, x, y):
    c.segment((x - 0.2, y), (x + 0.2, y), color="ink", width=1.6)
    for m, r in ((-1, True), (1, False)):
        cell(c, x + m * 0.44, y, 0.56, 0.32)
        circle_dna(c, x + m * 0.44, y, 0.085, second=False) if r else None


def shared(c, x, y):
    for k in range(6):
        for j in range(3):
            q = 0.115
            u, v = x - 0.36 + k * q, y - 0.17 + j * q
            fill = "ink" if k < 1 else GREY if k < 3 else "white"
            c.polygon([(u, v), (u + 0.09, v), (u + 0.09, v + 0.09), (u, v + 0.09)], fill=fill, color="ink", width=0.6)


@figure("b1-09-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The genome: 1 a genome read, 2 change before test. Three ways in: 3 free DNA, 4 by a phage, 5 by touch. "
            "The species: 6 shared genes. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The genome", [("1  a genome read", genome), ("2  change first", plates)]),
              ("Three ways in", [("3  free DNA", free), ("4  by a phage", virus), ("5  by touch", touch)]),
              ("The species", [("6  shared genes", shared)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
