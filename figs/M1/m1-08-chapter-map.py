"""M1, Chapter 8, fig:m1-08-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _m1_08 import HAZE, head, inch, ligand, one_pocket, protein, say
from bhb.figlib import figure, tint

W, H = 5.29, 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.82, 3.46), (3.62, W - 0.02)]


def steak(c, x, y):
    out = [(-0.42, 0.02), (-0.30, 0.18), (-0.05, 0.16), (0.12, 0.20), (0.36, 0.14), (0.44, -0.04), (0.26, -0.17), (0.0, -0.12), (-0.26, -0.18)]
    c.spline([(x + a, y + b) for a, b in out], closed=True, fill=tint("energy", 0.35), color="energy", width=1.0)
    c.spline([(x + 0.72 * a, y + 0.66 * b) for a, b in out], closed=True, fill=tint("protein", 0.35), color=None)
    c.spline([(x - 0.18, y + 0.05), (x, y + 0.01), (x + 0.2, y + 0.06)], color="white", width=1.2)


def pocket(c, x, y):
    protein(c, x, y - 0.03, 0.20, full=True)


def curve(c, x, y):
    x0, y0 = x - 0.42, y - 0.17
    c.arrow((x0, y0), (x0 + 0.88, y0), width=0.8)
    c.arrow((x0, y0), (x0, y0 + 0.42), width=0.8)
    c.path([(x0 + 0.78 * t, y0 + 0.36 * one_pocket(t, 0.14)) for t in np.linspace(0, 1, 50) ** 1.5], color="protein", width=1.6)
    c.path([(x0, y0 + 0.18), (x0 + 0.78 * 0.14, y0 + 0.18), (x0 + 0.78 * 0.14, y0)], color="accent", width=0.9, dash="dashed")


def clock(c, x, y):
    protein(c, x, y - 0.07, 0.15, way=90)
    ligand(c, x - 0.36, y + 0.13, 0.05)
    ligand(c, x + 0.36, y + 0.13, 0.05)
    c.arrow((x - 0.28, y + 0.13), (x - 0.08, y + 0.11), width=1.0)
    c.arrow((x + 0.08, y + 0.11), (x + 0.28, y + 0.13), width=1.0)


def fibre(c, x, y):
    for k in (-1, 0, 1):
        c.rounded_rect(x - 0.46, y + 0.12 * k - 0.05, x + 0.46, y + 0.12 * k + 0.055, 0.04, fill=tint("energy", 0.62), color="energy", width=0.7)
        for m in range(-4, 5):
            c.segment((x + 0.095 * m, y + 0.12 * k - 0.04), (x + 0.095 * m, y + 0.12 * k + 0.045), color=tint("energy", 0.25), width=0.6)


def scarce(c, x, y):
    for k, full in enumerate((True, False, True, False)):
        protein(c, x - 0.42 + 0.28 * k, y - 0.03, 0.115, full=full)


def table(c, x, y):
    c.path([(x - 0.42, y - 0.18), (x + 0.42, y - 0.18), (x + 0.42, y + 0.18), (x - 0.42, y + 0.18)], closed=True, color="ink", width=0.8, fill="white")
    c.path([(x - 0.42, y + 0.08), (x + 0.42, y + 0.08), (x + 0.42, y + 0.18), (x - 0.42, y + 0.18)], closed=True, color="ink", width=0.8, fill=HAZE)
    c.segment((x, y - 0.18), (x, y + 0.18), color="ink", width=0.7)
    for k, long in enumerate((0.26, 0.22, 0.14)):
        yy = y + 0.03 - 0.08 * k
        c.segment((x - 0.34, yy), (x - 0.34 + 0.08 + 0.06 * k, yy), color="muted", width=1.6)
        c.segment((x + 0.07, yy), (x + 0.07 + long, yy), color="accent", width=1.6)


@figure("m1-08-chapter-map", size=(W, H),
        alt="Seven numbered boxes in three groups, joined by arrows. Hold: 1 oxygen in red meat, 2 a pocket. Number: 3 the constant, 4 arriving and leaving. "
            "Use: 5 myoglobin at work, 6 a scarce partner, 7 reading a table.")
def chapter_map(c):
    inch(c, W, H)
    groups = [("Hold", [("1  oxygen in red meat", steak), ("2  a pocket", pocket)]),
              ("Number", [("3  the constant", curve), ("4  arriving and leaving", clock)]),
              ("Use", [("5  myoglobin at work", fibre), ("6  a scarce partner", scarce), ("7  reading a table", table)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.29, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.01, mid), (b - 0.01, mid), color="ink", width=1.6)
