"""B1, Chapter 4, fig:b1-04-chapter-map (index.md). Five sections in three groups, with a small picture for each."""

import numpy as np

from _b1_04 import CODE, GREEN, GREY, PALE, SHADE, ball, dots, head, heterocyst, oval, rod, say, scatter, w  # noqa: F401
from bhb.figlib import bio, figure, tint

W, H = w(1), 2.45
BH = 0.98
COLS = [(0.02, 1.62), (1.84, 3.44), (3.66, W - 0.02)]


def food(c, x, y):
    ball(c, x, y, 0.15)
    rng = np.random.default_rng(1)
    pts = scatter(rng, 34, (x - 0.66, x + 0.66, y - 0.25, y + 0.25), lambda u, v: rng.random() < 1 - 0.19 / max(np.hypot(u - x, v - y), 0.19), 0.075)
    dots(c, pts)


def shape(c, x, y):
    c.polygon(rod([(x - 0.62, y + 0.10), (x - 0.12, y + 0.10)], 0.17), fill=SHADE, color="ink", width=0.9)
    c.path([(x + 0.10, y - 0.17), (x + 0.36, y - 0.01)], color="ink", width=1.5)
    c.polygon(rod([(x + 0.34, y - 0.02), (x + 0.50, y + 0.12), (x + 0.64, y + 0.14)], 0.13), fill=SHADE, color="ink", width=0.9)
    c.path([(x + 0.02, y - 0.18), (x + 0.20, y - 0.18)], color="ink", width=1.2)


def small(c, x, y):
    c.polygon(rod([(x - 0.13, y - 0.02), (x, y + 0.03), (x + 0.13, y - 0.02)], 0.075), fill=SHADE, color="ink", width=0.8)


def giant(c, x, y):
    c.spline([(x - 0.66, y - 0.06), (x - 0.4, y + 0.02), (x - 0.1, y - 0.08), (x + 0.12, y - 0.04)], color="accent", width=1.6)
    bio.fly(c, (x + 0.64, y - 0.02), 90, 1, long=0.36)


def many(c, x, y):
    for k in range(9):
        u = x - 0.60 + 0.15 * k
        if k == 5:
            heterocyst(c, u, y + 0.10, 0.10, 0.095, 0.8)
        else:
            c.polygon(oval(u, y + 0.10, 0.075, 0.07), fill=GREEN, color="ink", width=0.7)
    for k, f in enumerate((GREEN, PALE, GREY)):
        c.polygon([(x - 0.55, y - 0.10 - 0.07 * k), (x + 0.55, y - 0.10 - 0.07 * k), (x + 0.55, y - 0.17 - 0.07 * k), (x - 0.55, y - 0.17 - 0.07 * k)], fill=f, color="ink", width=0.6)


@figure("b1-04-chapter-map", size=(W, H), aspect="equal",
        alt="A map with five numbered boxes in three groups. What diffusion gives: 1 food, with a round cell and dots, and 2 shape, with a rod and a stalked "
            "cell. The two ends: 3 the smallest, with a tiny curved cell, and 4 the giant, with a long thread beside a fly. Together: 5 chains and mats, with "
            "a chain of cells over a layered block. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("What diffusion gives", [("1  food", food), ("2  shape", shape)]),
              ("The two ends", [("3  the smallest", small), ("4  the giant", giant)]),
              ("Together", [("5  chains and mats", many)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.535 - 1.07 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8)
            icon(c, (x0 + x1) / 2, y + 0.14)
            say(c, (x0 + x1) / 2, y - 0.35, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
