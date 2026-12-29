"""B1, Chapter 1, fig:b1-01-chapter-map (index.md). Five sections in three groups, with a small picture for each."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, MID, PALE, SHADE, hairs, head, oval, rod, salt, say, slipper, w
from bhb.figlib import figure, tint

W, H = w(1), 2.55
BH = 0.98
COLS = [(0.02, 1.62), (1.86, 3.46), (3.70, W - 0.02)]


def drop(c, x, y):
    c.polygon(oval(x, y, 0.60, 0.21, n=90), fill=FAINT, color="ink", width=0.9)
    out, groove = slipper(x - 0.14, y + 0.02, 0.52, 0.14, 15)
    hairs(c, out, 0.03, 3)
    c.polygon(out, fill=SHADE, color="ink", width=0.7)
    for dx, dy, g in ((0.22, 0.08, 30), (0.34, -0.04, -20), (0.14, -0.10, 70), (-0.32, -0.10, 0)):
        c.polygon(rod(x + dx, y + dy, 0.08, 0.03, g, n=6), fill="ink", color=None)


def small(c, x, y):
    salt(c, x - 0.42, y, 0.42, width=0.8)
    out, _ = slipper(x - 0.02, y, 0.36, 0.09, 80)
    c.polygon(out, fill=SHADE, color="ink", width=0.7)
    c.circle((x + 0.24, y), 0.045, fill=PALE, color="ink", width=0.6)
    c.polygon(rod(x + 0.42, y, 0.055, 0.024, 40, n=6), fill="ink", color=None)
    c.circle((x + 0.56, y), 0.008, fill="ink", color=None)


def limit(c, x, y):
    t = np.linspace(-0.62, 0.62, 200)
    for dy, late in ((0.10, 0.0), (-0.10, 0.8)):
        c.path(np.stack([x + t, y + dy + 0.065 * np.sin(2 * math.pi * t / 0.25 - late * np.clip(t / 0.2 + 0.5, 0, 1))], axis=1), color="ink", width=1.1)
    c.polygon([(x - 0.12, y - 0.19), (x + 0.10, y - 0.19), (x + 0.10, y - 0.01), (x - 0.12, y - 0.01)], color="accent", width=1.0)


def dyes(c, x, y):
    c.polygon(rod(x - 0.34, y, 0.50, 0.21, 20), fill="accent", color=None)
    c.rounded_rect(x + 0.06, y - 0.20, x + 0.64, y + 0.20, 0.04, fill=MID, color=None)
    c.polygon(rod(x + 0.35, y, 0.46, 0.19, 20), fill="white", color=None)


def electrons(c, x, y):
    c.polygon([(x, y + 0.24), (x - 0.12, y + 0.10), (x, y - 0.03), (x + 0.12, y + 0.10)], fill=tint("accent", 0.72), color=None)
    for m in (1, -1):
        u = x + m * 0.27
        c.polygon([(u - 0.10, y + 0.02), (u + 0.10, y + 0.02), (u + 0.10, y + 0.18), (u - 0.10, y + 0.18)], fill=GREY, color="ink", width=0.7)
        c.path([(u - 0.06, y + 0.05), (u + 0.06, y + 0.15)], color="white", width=0.8)
        c.path([(u - 0.06, y + 0.15), (u + 0.06, y + 0.05)], color="white", width=0.8)
    c.polygon(rod(x, y - 0.13, 0.52, 0.19), fill="white", color="ink", width=0.9)
    c.polygon(rod(x, y - 0.13, 0.46, 0.13), fill=PALE, color="ink", width=0.5)


@figure("b1-01-chapter-map", size=(W, H), aspect="equal",
        alt="A map with five numbered boxes in three groups. The letters: 1 a drop of water, 2 how small. Light: 3 the limit of light, 4 dyes. Electrons: 5 finer "
            "pictures. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The letters", [("1  a drop of water", drop), ("2  how small", small)]),
              ("Light", [("3  the limit of light", limit), ("4  dyes", dyes)]),
              ("Electrons", [("5  finer pictures", electrons)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.56 - 1.12 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.14)
            say(c, (x0 + x1) / 2, y - 0.34, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
