"""P1, Chapter 12, fig:p1-12-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _p1_12 import BROWN, DIP, DIPS, GREEN, HAP, bean_seed, embryo_sac, frond, head, heart, moss_shoot, nodding, pollen, say, spore, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.84, 3.44), (3.62, W - 0.02)]


def dry(c, x, y):
    moss_shoot(c, x - 0.32, y - 0.21, 0.35, wet=False, fill=BROWN, rows=6, leaf=0.17, threads=False, width=0.4)
    c.arrow((x - 0.14, y), (x + 0.08, y), color="ink", width=1.1)
    moss_shoot(c, x + 0.34, y - 0.21, 0.35, wet=True, fill=GREEN, rows=6, leaf=0.165, threads=False, width=0.4)


def arc(a0, a1, r, wide, x, y):
    t = np.radians(np.linspace(a0, a1, 60))
    return sh.tube(np.stack([x + r * np.cos(t), y + r * np.sin(t)], 1), wide)


def round_(c, x, y):
    c.polygon(arc(90, 270, 0.21, 0.09, x, y), fill=HAP, color="ink", width=0.7)
    c.polygon(arc(90, -90, 0.21, 0.09, x, y), fill=DIP, color="ink", width=0.7)
    moss_shoot(c, x - 0.52, y - 0.17, 0.34, rows=6, leaf=0.16, threads=False, width=0.4)
    nodding(c, x + 0.48, y - 0.20, 0.38, s=0.17, width=1.2)


def fern(c, x, y):
    frond(c, [(x - 0.60, y - 0.10), (x - 0.35, y + 0.02), (x - 0.08, y + 0.05), (x + 0.16, y + 0.0)], 0.40, pairs=11, lobes=5, bare=0.12, width=0.35)
    heart(c, x + 0.44, y + 0.02, 0.32)


def plan(c, x, y):
    for u, two in ((-0.42, False), (0.42, True)):
        moss_shoot(c, x + u, y - 0.21, 0.35, rows=6, leaf=0.165, threads=False, width=0.4, fill=DIP if two else HAP)
    c.label((x - 0.13, y - 0.04), "n", pos="center")
    c.label((x + 0.11, y - 0.04), "2n", pos="center")


def hidden(c, x, y):
    pollen(c, x - 0.38, y, 0.17)
    embryo_sac(c, x + 0.24, y, 0.62, width=0.8)


def travel(c, x, y):
    spore(c, x - 0.50, y, 0.045)
    for k, (u, v) in enumerate(((-0.62, 0.10), (-0.40, 0.12), (-0.34, -0.08), (-0.60, -0.12))):
        spore(c, x + u, y + v, 0.045)
    bean_seed(c, x + 0.26, y + 0.01, 0.62, fill=DIPS, cut=True)


@figure("p1-12-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Two green plants: 1 a dry moss, 2 one round, 3 a fern. How we know: 4 one plan. The bean: 5 the hidden "
            "body, 6 spore or seed. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Two green plants", [("1  a dry moss", dry), ("2  one round", round_), ("3  a fern", fern)]),
              ("How we know", [("4  one plan", plan)]),
              ("The bean", [("5  the hidden body", hidden), ("6  spore or seed", travel)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.30, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="ink", width=1.6)
