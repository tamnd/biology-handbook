"""B1, Chapter 6, fig:b1-06-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _b1_06 import CODE, FAINT, GREY, SHADE, head, rod, say, tube, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.80), (2.02, 3.54), (3.76, W - 0.02)]


def night(c, x, y):
    for dx, n in ((-0.52, 1), (-0.12, 2), (0.42, 4)):
        for k in range(n):
            u = x + dx + (0 if n < 4 else (-0.11 if k % 2 else 0.11))
            v = y + (0 if n == 1 else (0.06 if k < n / 2 else -0.06))
            rod(c, u, v, 0.19, 0.085, 0, fill=SHADE, width=0.7)
    c.arrow((x - 0.39, y), (x - 0.26, y), color="ink", width=0.9)
    c.arrow((x + 0.02, y), (x + 0.15, y), color="ink", width=0.9)


def axes(c, x, y):
    c.path([(x - 0.5, y + 0.24), (x - 0.5, y - 0.18), (x + 0.5, y - 0.18)], color="ink", width=0.9)


def day(c, x, y):
    axes(c, x, y)
    c.spline([(x - 0.46, y - 0.12), (x - 0.28, y - 0.10), (x - 0.02, y + 0.14), (x + 0.14, y + 0.20), (x + 0.48, y + 0.20)], color="accent", width=1.7)


def food(c, x, y):
    axes(c, x, y)
    t = np.linspace(0, 1, 40)
    c.path(np.stack([x - 0.5 + t, y - 0.18 + 0.44 * t / (0.14 + t)], axis=1), color="accent", width=1.7)


def heat(c, x, y):
    axes(c, x, y)
    for m in (-0.30, 0.0, 0.30):
        c.spline([(x + m - 0.17, y - 0.16), (x + m - 0.03, y + 0.06), (x + m + 0.07, y + 0.19), (x + m + 0.13, y - 0.16)], color="accent", width=1.4)


def oxygen(c, x, y):
    rng = np.random.default_rng(1)
    for k, u in enumerate((-0.30, 0.0, 0.30)):
        tube(c, x + u, y - 0.24, y + 0.26, 0.10, fill=FAINT, width=0.9)
        for _ in range(16):
            lo, hi = ((0.02, 0.06), (-0.19, -0.05), (-0.18, 0.05))[k]
            c.circle((x + u + rng.uniform(-0.06, 0.06), y + rng.uniform(lo, hi)), 0.013, fill="ink", color=None)


def film(c, x, y):
    c.segment((x - 0.58, y - 0.20), (x + 0.58, y - 0.20), color="ink", width=1.6)
    t = np.linspace(-1, 1, 40)
    c.polygon([(x - 0.46, y - 0.19), *[(x + 0.46 * u, y - 0.19 + 0.42 * np.sqrt(max(0, 1 - u * u))) for u in t], (x + 0.46, y - 0.19)], fill=tint("accent", 0.88), color="accent", width=0.9)
    for u, v in ((-0.28, -0.12), (0.0, -0.12), (0.28, -0.12), (-0.15, 0.0), (0.15, 0.0), (0.0, 0.12)):
        rod(c, x + u, y + v, 0.19, 0.08, 0, fill=GREY if v < 0.05 and abs(u) < 0.1 else "white", width=0.7)


@figure("b1-06-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. One culture: 1 one cell overnight, 2 the four parts of a growth curve, 3 food and speed. The place: 4 "
            "heat, acid and salt, 5 oxygen. The surface: 6 life on a surface. Arrows lead from the first group to the second and from the second to the third. Each "
            "box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("One culture", [("1  one cell overnight", night), ("2  a growth curve", day), ("3  food and speed", food)]),
              ("The place", [("4  heat, acid, salt", heat), ("5  oxygen", oxygen)]),
              ("The surface", [("6  life in a film", film)])]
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
