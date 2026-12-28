"""F12, Chapter 11, fig:f12-11-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _f12_11 import FAINT, GREY, PALE, RED, baby, brain, clock, face, head, line, moon, night, put, sack, say, sun, w
from bhb.figlib import figure

W, H = w(1), 2.60
BH = 1.02
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def night_line(c, x, y):
    night(c, x - 0.62, x + 0.62, {"awake": y + 0.24, "rem": y + 0.08, "light": y - 0.08, "slow": y - 0.24}, width=1.0, rem=2.4)


def two(c, x, y):
    sack(c, x - 0.30, y - 0.29, 0.60, 0.9, 0.8)
    clock(c, x + 0.34, y - 0.02, 0.24, 9, 0, 0.8)


def cave(c, x, y):
    """A cave in a hill, with a tent and a lamp in it, and the sun outside."""
    c.spline([(x - 0.70, y - 0.28), (x - 0.60, y - 0.02), (x - 0.38, y + 0.17), (x - 0.10, y + 0.25), (x + 0.18, y + 0.19), (x + 0.40, y + 0.0), (x + 0.56, y - 0.28)], fill=GREY,
              color="ink", width=0.9)
    c.spline([(x - 0.50, y - 0.27), (x - 0.42, y - 0.06), (x - 0.20, y + 0.08), (x + 0.06, y + 0.09), (x + 0.24, y - 0.03), (x + 0.33, y - 0.27)], color="ink", width=0.9, fill="white")
    c.segment((x - 0.70, y - 0.28), (x + 0.70, y - 0.28), color="ink", width=1.2)
    c.polygon([(x - 0.38, y - 0.27), (x - 0.19, y - 0.02), (x + 0.0, y - 0.27)], fill=RED, color="ink", width=0.9)
    c.path([(x - 0.24, y - 0.27), (x - 0.19, y - 0.10), (x - 0.14, y - 0.27)], color="ink", width=0.7)
    c.polygon([(x + 0.13, y - 0.27), (x + 0.21, y - 0.27), (x + 0.20, y - 0.15), (x + 0.14, y - 0.15)], fill="white", color="ink", width=0.8)
    c.segment((x + 0.17, y - 0.15), (x + 0.17, y - 0.10), color="ink", width=0.8)
    sun(c, x + 0.56, y + 0.17, 0.075, rays=10, width=0.9)


def ages(c, x, y):
    c.segment((x - 0.68, y - 0.28), (x + 0.68, y - 0.28), color="ink", width=1.0)
    baby(c, put(x - 0.34, y - 0.27, 0.44), 0.7)
    q = put(x + 0.36, y - 0.01, 0.52)
    face(c, q, "shut", 0.8)
    beard(c, q)


def beard(c, q):
    """White hair and a moustache."""
    line(c, *q([(-0.42, -0.155), (-0.36, -0.15), (-0.29, -0.19)]), width=2.4, color="muted")
    line(c, *q([(0.06, 0.20), (0.20, 0.28), (0.36, 0.18), (0.41, 0.02), (0.36, -0.12), (0.27, -0.16)]), width=1.6, color="muted")


def use(c, x, y):
    q = put(x, y - 0.0, 0.60)
    face(c, q, "shut", 0.8)
    brain(c, q, 0.8)


def bad(c, x, y):
    """Somebody lies awake with open eyes; the moon is in the window."""
    c.polygon([(x - 0.66, y - 0.28), (x + 0.68, y - 0.28), (x + 0.68, y - 0.18), (x - 0.66, y - 0.18)], fill=PALE, color="ink", width=0.9)
    c.segment((x - 0.68, y - 0.30), (x - 0.68, y + 0.06), color="ink", width=2.0)
    c.polygon([(x - 0.62, y - 0.17), (x - 0.26, y - 0.17), (x - 0.28, y - 0.08), (x - 0.60, y - 0.08)], fill="white", color="ink", width=0.8)
    c.spline([(x - 0.26, y - 0.18), (x - 0.20, y - 0.02), (x + 0.05, y + 0.03), (x + 0.35, y - 0.03), (x + 0.58, y - 0.01), (x + 0.68, y - 0.18)], color="ink", width=0.9, fill=RED)
    c.circle((x - 0.42, y + 0.02), 0.115, fill="white", color="ink", width=1.0)
    for e in (-0.045, 0.045):
        c.circle((x - 0.42 + e, y + 0.035), 0.016, fill="ink", color=None)
    line(c, (x - 0.455, y - 0.035), (x - 0.42, y - 0.035), (x - 0.385, y - 0.035), width=0.8)
    c.polygon([(x + 0.20, y + 0.08), (x + 0.58, y + 0.08), (x + 0.58, y + 0.32), (x + 0.20, y + 0.32)], fill=FAINT, color="ink", width=0.9)
    moon(c, x + 0.39, y + 0.20, 0.075)


@figure("f12-11-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The night: 1 a night as a line, 2 two reasons to be sleepy. The clock: 3 the clock in the cave, 4 from baby to old age. "
            "The use: 5 what sleep is for, 6 bad nights. Arrows lead from group to group. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The night", [("1  a night as a line", night_line), ("2  two reasons", two)]),
              ("The clock", [("3  the cave", cave), ("4  baby to old age", ages)]),
              ("The use", [("5  what sleep is for", use), ("6  bad nights", bad)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
