"""A1, Chapter 11, fig:a1-11-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _a1_11 import (GREY, PALE, RED, SHADE, bare_beetle, grasshopper, grub, head, ladybird_side, line, moth, oval, put, round_pupa, say, tip_beetle,
                    tip_fly, w, wasp)
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.86, 3.50), (3.74, W - 0.02)]


def beetle(c, x, y):
    c.segment((x - 0.62, y - 0.17), (x + 0.62, y - 0.17), width=1.2)
    ladybird_side(c, put(x, y - 0.10, 0.62), 0.8)


def four(c, x, y):
    """A beetle and a spider."""
    bare_beetle(c, put(x - 0.34, y, 0.44, -90), 0.7)
    for m in (1, -1):
        for a, b, d in ((0.10, 0.30, 0.44), (0.05, 0.14, 0.34), (-0.02, -0.12, -0.30), (-0.06, -0.26, -0.42)):
            c.path([(x + 0.36 + a * 0.5, y), (x + 0.36 + b * 0.62, y + m * 0.13), (x + 0.36 + d * 0.62, y + m * 0.20)], color="ink", width=0.8)
    c.polygon(oval(x + 0.24, y, 0.13, 0.10), fill=PALE, color="ink", width=0.8)
    c.polygon(oval(x + 0.41, y, 0.075, 0.06), fill=PALE, color="ink", width=0.8)


def tube(c, x, y):
    p = np.array([(x - 0.55, y), (x - 0.10, y)])
    line(c, *p, width=7.0)
    for a, b in (((0.25, 0.13), (0.56, 0.18)), ((0.25, 0.13), (0.56, 0.07)), ((0.25, -0.13), (0.56, -0.18)), ((0.25, -0.13), (0.56, -0.07))):
        line(c, (x - 0.10, y), (x + 0.05, y + a[1] * 0.6), (x + a[0], y + a[1]), width=4.2)
        line(c, (x + a[0], y + a[1]), (x + b[0], y + b[1]), width=1.2)
    line(c, *p, width=5.2, color="white")
    for m in (1, -1):
        line(c, (x - 0.12, y), (x + 0.05, y + m * 0.078), (x + 0.25, y + m * 0.13), width=2.6, color="white")
    for u in np.linspace(-0.50, -0.14, 6):
        c.path([(x + u, y - 0.035), (x + u, y + 0.035)], color="ink", width=0.7)


def wing(c, x, y):
    t = np.linspace(0, 1, 40)
    p = np.stack([x - 0.55 + 1.12 * t, y - 0.05 + 0.10 * t], axis=1)
    c.polygon(sh.tube(p, 0.05 + 0.27 * np.sin(np.pi * t**1.4 * 0.86)), fill=SHADE, color="ink", width=1.0)
    for e in (0.10, 0.03, -0.05):
        line(c, (x - 0.53, y - 0.05), (x - 0.05, y + e * 0.8), (x + 0.42, y + e + 0.03), width=0.6)


def change(c, x, y):
    grub(c, put(x - 0.36, y, 0.52), 0.75)
    c.arrow((x - 0.05, y), (x + 0.15, y), width=1.2)
    round_pupa(c, put(x + 0.43, y, 0.42), 0.75)


def orders(c, x, y):
    tip_beetle(c, put(x - 0.43, y - 0.02, 0.38))
    moth(c, put(x - 0.02, y, 0.42))
    wasp(c, put(x + 0.42, y, 0.38))


def pairs(c, x, y):
    c.path([(x - 0.55, y), (x - 0.35, y)], width=1.2)
    c.path([(x - 0.35, y - 0.12), (x - 0.35, y + 0.12)], width=1.2)
    for m, n in ((1, 9), (-1, 2)):
        c.path([(x - 0.35, y + 0.12 * m), (x - 0.12, y + 0.12 * m)], width=1.2)
        for i in range(n):
            c.circle((x - 0.03 + 0.12 * (i % 5) + 0.06 * (i // 5), y + 0.12 * m + (0.045 if n > 2 else 0) * (1 if i < 5 else -1)), 0.042, fill=RED if m > 0 else GREY, color="ink", width=0.4)


@figure("a1-11-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The body: 1 a ladybird, 2 insect or not, 3 air in tubes. The change: 4 wings, 5 two ways to grow up. "
            "The many: 6 the large orders, 7 why so many. Arrows lead from the first group to the second and from the second to the third. Each box holds a "
            "small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The body", [("1  a ladybird", beetle), ("2  insect or not", four), ("3  air in tubes", tube)]),
              ("The change", [("4  wings", wing), ("5  two ways to grow up", change)]),
              ("The many", [("6  the large orders", orders), ("7  why so many", pairs)])]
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
