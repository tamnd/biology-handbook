"""A1, Chapter 9, fig:a1-09-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _a1_09 import GREY, SHADE, bear, head, moss, priapulid, s_worm, say, tun, velvet_worm, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.88, 3.50), (3.76, W - 0.02)]


def spoon(c, x, y):
    c.path([(x + 0.18, y - 0.02), (x + 0.64, y + 0.10)], color="ink", width=2.4)
    c.polygon(sh.blob(0.30, 0.075, 0, n=40) + np.array([x - 0.08, y - 0.06]), fill="white", color="ink", width=1.0)
    moss(c, x - 0.08, y - 0.05, 0.24, 0.20, seed="spoon", shoots=14)


def shed(c, x, y):
    s_worm(c, x + 0.14, y, 0.86, wide=0.13, fill=SHADE, edge="accent", width=0.8, tall=0.0)
    for m in (1, -1):
        c.spline([(x - 0.56, y + m * 0.015), (x - 0.44, y + m * 0.075), (x - 0.22, y + m * 0.10), (x + 0.02, y + m * 0.105)], color="ink", width=1.3)


def press(c, x, y):
    t = np.linspace(0, 1, 60)
    p = np.stack([x - 0.52 + 1.04 * t, y + 0.10 * np.sin(2 * np.pi * t * 1.1)], axis=1)
    c.polygon(sh.tube(p, 0.17), fill=SHADE, color="ink", width=1.8)
    for u in (0.17, 0.5, 0.83):
        k = int(u * 59)
        n = sh.normals(p)[k]
        c.arrow(p[k] - n * 0.005, p[k] + n * 0.075, color="accent", width=0.9)
        c.arrow(p[k] + n * 0.005, p[k] - n * 0.075, color="accent", width=0.9)


def cells(c, x, y):
    pts = {"a": (0, 0.19), "b": (-0.24, 0.02), "c": (0.20, 0.02), "d": (0.02, -0.15), "e": (0.38, -0.15)}
    for p, q in ("ab", "ac", "cd", "ce"):
        c.segment(np.array(pts[p]) + (x, y), np.array(pts[q]) + (x, y), color="ink", width=1.0)
    for k, (u, v) in pts.items():
        c.circle((x + u, y + v), 0.068, fill="accent" if k == "d" else "white", color="ink", width=0.9)


def walker(c, x, y):
    bear(c, x, y + 0.02, 0.78, edge="accent", width=0.9)


def dry(c, x, y):
    tun(c, x - 0.42, y - 0.01, 0.40, edge="accent", width=0.8)
    c.arrow((x - 0.14, y), (x + 0.10, y), color="ink", width=1.0, both=True)
    bear(c, x + 0.43, y + 0.01, 0.52, edge="accent", width=0.7, claws=False)


def others(c, x, y):
    velvet_worm(c, x - 0.16, y, 0.66, fill=GREY, pairs=10)
    priapulid(c, x + 0.46, y + 0.01, 0.44, fill=GREY)


@figure("a1-09-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. Skin: 1 a spoon of moss, 2 a skin is shed. Worm: 3 under pressure, 4 cells on a list. "
            "Bear and others: 5 eight short legs, 6 what it survives, 7 neighbours. Arrows lead from the first group to the second and from the second to the third. "
            "Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Skin", [("1  a spoon of moss", spoon), ("2  a skin is shed", shed)]),
              ("Worm", [("3  under pressure", press), ("4  cells on a list", cells)]),
              ("Bear and others", [("5  eight short legs", walker), ("6  what it survives", dry), ("7  neighbours", others)])]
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
