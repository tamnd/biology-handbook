"""P1, Chapter 3, fig:p1-03-chapter-map (index.md). Seven sections in three rows, with a small picture for each."""

import numpy as np

from _p1_03 import (GREY, GROUND, GROUND_LINE, SKIN, WATER, XYLEM_LINE, around, box, bundle, head, oval, row, say, sieve, soft, stalk, stone, voronoi, w)
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.30
BW, GAP = 1.01, 0.045
MID = [BW / 2 + 0.02 + k * (BW + GAP + 0.003) for k in range(5)]


def cut_stalk(c, x, y):
    stalk(c, x, y + 0.40, 0.50, width=0.9, inside=False)


def leaf_skin(c, x, y):
    row(c, [(x + 0.40, y - 0.02), (x - 0.40, y - 0.02)], 0.16, 0.11, "map")
    c.segment((x - 0.40, y + 0.10), (x + 0.40, y + 0.10), color="ink", width=1.8)
    c.polygon([(x + 0.02, y + 0.10), (x + 0.07, y + 0.36), (x + 0.11, y + 0.10)], fill=SKIN, color="ink", width=0.7)


def filling(c, x, y):
    p = np.array([(-0.24, 0.0), (0.0, 0.02), (0.24, -0.01), (-0.12, 0.21), (0.12, 0.22)]) + (x, y + 0.02)
    for q in voronoi(p, 0.008, 1.0):
        c.polygon(soft(q, 0.36, 3), fill=GROUND, color=GROUND_LINE, width=0.9)


def water_pipe(c, x, y):
    c.polygon(box(x - 0.12, y - 0.12, x + 0.12, y + 0.36), fill=WATER, color=XYLEM_LINE, width=0.9)
    for u in np.linspace(y - 0.06, y + 0.30, 5):
        c.segment((x - 0.12, u), (x + 0.12, u), color=XYLEM_LINE, width=1.8)
    c.arrow((x + 0.26, y - 0.10), (x + 0.26, y + 0.34), color="ink", width=1.2)


def sugar_pipe(c, x, y):
    sieve(c, x, y - 0.12, y + 0.36, (y + 0.04, y + 0.24), 0.13, width=0.9, tilt=0.03)
    c.arrow((x + 0.28, y + 0.34), (x + 0.28, y - 0.12), color="ink", width=3.0)


def hard(c, x, y):
    stone(c, x - 0.15, y + 0.12, 0.17, "m1", layers=4)
    stone(c, x + 0.18, y + 0.12, 0.15, "m2", layers=4)


def plan(c, x, y):
    c.circle((x - 0.62, y + 0.10), 0.22, fill=GROUND, color=GREY, width=1.0)
    bundle(c, x - 0.62, y + 0.10, 0.15)
    c.circle((x, y + 0.10), 0.22, fill=GROUND, color=GREY, width=1.0)
    for k in range(6):
        bundle(c, *around(x, y + 0.10, 0.14, 60 * k), 0.09, angle=60 * k, width=0.4)
    c.polygon(sh.capsule(0.62, 0.12) + (x + 0.66, y + 0.10), fill=GROUND, color=GREY, width=1.0)
    for u in (-0.18, 0.0, 0.18):
        bundle(c, x + 0.66 + u, y + 0.10, 0.09, angle=-90, width=0.4)


@figure("p1-03-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three rows. Top row: 1 a cut stalk. Middle row, five boxes: 2 skin, 3 ground tissue, 4 water pipes, 5 sugar pipes, "
            "6 hard cells. Bottom row: 7 one plan. Arrows lead from box 1 down to the middle row and from the middle row down to box 7. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = W / 2

    def frame(x, y0, y1, wide, n, words, icon):
        c.rounded_rect(x - wide / 2, y0, x + wide / 2, y1, 0.07, color="muted", width=0.8, fill="white")
        head(c, x - wide / 2 + 0.05, y1 - 0.13, str(n), pos="right")
        say(c, x, y0 + 0.13, words)
        icon(c, x, y0 + 0.42)

    frame(x, 2.42, H - 0.02, 1.6, 1, "a cut stalk", cut_stalk)
    y0, y1 = 1.16, 2.10
    for m, n, words, icon in zip(MID, range(2, 7), ("skin", "ground tissue", "water pipes", "sugar pipes", "hard cells"), (leaf_skin, filling, water_pipe, sugar_pipe, hard), strict=True):
        frame(m, y0, y1, BW, n, words, icon)
    frame(x, 0.02, 0.84, 2.3, 7, "one plan", plan)
    top, low = 2.27, 1.00
    c.segment((x, 2.42), (x, top), color="ink", width=1.2)
    c.segment((MID[0], top), (MID[-1], top), color="ink", width=1.2)
    c.segment((MID[0], low), (MID[-1], low), color="ink", width=1.2)
    for m in MID:
        c.arrow((m, top), (m, y1 + 0.01), color="ink", width=1.2)
        c.segment((m, y0), (m, low), color="ink", width=1.2)
    c.arrow((x, low), (x, 0.85), color="ink", width=1.2)
