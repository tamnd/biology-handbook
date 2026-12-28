"""A1, Chapter 8, fig:a1-08-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _a1_08 import GREY, PALE, SHADE, earthworm, head, leech, ragworm, say, valve_side, w, worm
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]


def night(c, x, y):
    c.segment((x - 0.62, y - 0.02), (x + 0.62, y - 0.02), color="ink", width=1.0)
    c.rounded_rect(x - 0.42, y - 0.22, x - 0.28, y - 0.02, 0.03, fill=PALE, color="ink", width=0.7)
    worm(c, [(x - 0.35, y - 0.18), (x - 0.35, y), (x - 0.22, y + 0.07), (x + 0.10, y + 0.05), (x + 0.45, y + 0.10)], 0.085, 26, fill=GREY, edge=GREY, width=0.3, groove="white", gw=0.5)


def rear(c, x, y):
    for k in range(5):
        h = (0.15, 0.15, 0.15, 0.14, 0.12)[k]
        c.rounded_rect(x - 0.56 + 0.18 * k, y - h, x - 0.38 + 0.18 * k, y + h, 0.03, fill=PALE, color="ink", width=0.7)
    c.polygon([(x + 0.34, y - 0.11), (x + 0.44, y - 0.11), (x + 0.44, y + 0.11), (x + 0.34, y + 0.11)], fill="accent", color="ink", width=0.7)
    c.spline([(x + 0.44, y - 0.09), (x + 0.56, y - 0.05), (x + 0.58, y), (x + 0.56, y + 0.05), (x + 0.44, y + 0.09)], fill=GREY, color="ink", width=0.7)


def wave(c, x, y):
    u = x - 0.60
    for d in (0.10, 0.10, 0.10, 0.17, 0.17, 0.17, 0.10, 0.10, 0.10):
        h = 0.13 if d < 0.15 else 0.085
        c.polygon([(u, y - h), (u + d, y - h), (u + d, y + h), (u, y + h)], fill=tint("ink", 0.45) if d < 0.15 else "white", color="ink", width=0.7)
        u += d


def crown(c, x, y):
    s = 0.95
    v = valve_side(1, 0.20, s) + np.array([x + 0.05, y + 0.02])
    u = valve_side(-1, 0.28, s) + np.array([x + 0.05, y - 0.01])
    c.path([(x - 0.62, y - 0.02), (x - 0.38, y - 0.01)], color="ink", width=2.4)
    c.polygon(v, fill=SHADE, color="ink", width=0.9)
    c.polygon(u, fill=PALE, color="ink", width=0.9)
    for k in range(6):
        c.path([(x + 0.02 + 0.07 * k, y - 0.10), (x + 0.06 + 0.07 * k, y + 0.08)], color="accent", width=1.3)


@figure("a1-08-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The ring: 1 a worm at night, 2 made at the rear, 3 a wave. The worms: 4 bristle worms, 5 "
            "earthworms, 6 leeches and tree. The crown: 7 a crown of tentacles. Arrows lead from the first group to the second and from the second to the "
            "third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The ring", [("1  a worm at night", night), ("2  made at the rear", rear), ("3  a wave", wave)]),
              ("The worms", [("4  bristle worms", lambda c, x, y: ragworm(c, x, y, 1.05)), ("5  earthworms", lambda c, x, y: earthworm(c, x, y, 1.05)), ("6  leeches and tree", lambda c, x, y: leech(c, x, y, 0.85))]),
              ("The crown", [("7  tentacles", crown)])]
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
