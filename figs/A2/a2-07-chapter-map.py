"""A2, Chapter 7, fig:a2-07-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _a2_07 import GREY, SKIN, eyeball, finger, head, ring, say, snail, strokes, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.58), (1.84, 3.40), (3.66, W - 0.02)]


def signal(c, x, y):
    c.arrow((x - 0.62, y - 0.02), (x - 0.36, y - 0.02), width=1.8)
    c.segment((x - 0.26, y - 0.14), (x + 0.62, y - 0.14), color="ink", width=0.7)
    strokes(c, x - 0.20 + 0.76 * np.array([0, 0.10, 0.22, 0.38, 0.58, 0.80, 1.0]), y - 0.14, 0.26)


def eye(c, x, y):
    eyeball(c, x + 0.10, y, 0.23)
    for m in (1, -1):
        c.segment((x - 0.62, y + m * 0.20), (x - 0.24, y + m * 0.07), color="accent", width=1.1)


def snail_box(c, x, y):
    snail(c, x + 0.12, y, 0.19, turns=2.2, start=160)
    for r in (0.10, 0.20, 0.30):
        t = np.radians(np.linspace(-35, 35, 16))
        c.path(np.stack([x - 0.64 + r * np.cos(t), y + r * np.sin(t)], axis=1), color="accent", width=1.3)


def turn(c, x, y):
    ring(c, x, y + 0.01, 0.18, 0.3, thick=0.12)


def touch(c, x, y):
    finger(c, x - 0.14, y - 0.03, 0.27)
    for m in (0.10, 0.26):
        c.polygon([(x + m, y - 0.20), (x + m + 0.05, y - 0.20), (x + m + 0.05, y + 0.10), (x + m + 0.025, y + 0.18), (x + m, y + 0.10)], fill=GREY, color="ink", width=0.6)


def nose(c, x, y):
    p = sh.spline(np.array([(x + 0.12, y + 0.27), (x + 0.02, y + 0.16), (x - 0.10, y + 0.02), (x - 0.12, y - 0.05), (x - 0.02, y - 0.10), (x + 0.04, y - 0.12), (x + 0.02, y - 0.17), (x - 0.02, y - 0.22), (x + 0.06, y - 0.26)]), 8)
    c.polygon([*p, (x + 0.42, y - 0.26), (x + 0.42, y + 0.27)], fill=SKIN, color="none", width=0)
    c.path(p, color="ink", width=1.1)
    for k in (0, 1):
        t = np.linspace(0, 1, 30)
        c.path(np.stack([x - 0.62 + 0.38 * t, y - 0.16 + 0.12 * k + 0.09 * t + 0.03 * np.sin(8 * t)], axis=1), color="accent", width=1.3)


@figure("a2-07-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The plan: 1 one signal. In the head: 2 the eye, 3 the ear, 4 balance. Skin, nose, mouth: 5 touch, 6 "
            "smell, taste, pain. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The plan", [("1  one signal", signal)]),
              ("In the head", [("2  the eye", eye), ("3  the ear", snail_box), ("4  balance", turn)]),
              ("Skin, nose, mouth", [("5  touch", touch), ("6  smell, taste, pain", nose)])]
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
        c.arrow((a + 0.04, mid), (b - 0.04, mid), color="ink", width=1.6)
