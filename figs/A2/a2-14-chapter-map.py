"""A2, Chapter 14, fig:a2-14-chapter-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np
from _a2_14 import BLOOD, SALT, SHADES, WATER, ball, box, dots, head, pipe, say, slope, w, winding

from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.62), (1.86, 3.50), (3.74, W - 0.02)]


def tubes(c, x, y):
    for k, i in enumerate((0, 2, 3, 4, 5, 7)):
        a = x - 0.60 + 0.24 * k
        p = [(a - 0.07, y + 0.22), (a - 0.07, y - 0.12), *[(a - 0.07 * np.cos(v), y - 0.12 - 0.07 * np.sin(v)) for v in np.linspace(0, np.pi, 12)], (a + 0.07, y - 0.12), (a + 0.07, y + 0.22)]
        c.polygon([(a - 0.07, y + 0.10), *p[1:-1], (a + 0.07, y + 0.10)], fill=SHADES[i], color=None)
        c.path(p, color="ink", width=0.9)


def nephron(c, x, y):
    q = np.vstack([[(x - 0.42, y + 0.02), (x - 0.42, y - 0.02)], [(x - 0.35 - 0.07 * np.cos(v), y - 0.02 - 0.07 * np.sin(v)) for v in np.linspace(0, np.pi, 10)], winding(x - 0.28, y + 0.05, 0.12, 0.30, 4, down=False)[1:-1],
                   [(x + 0.08, y - 0.14)], [(x + 0.15 - 0.07 * np.cos(v), y - 0.14 - 0.07 * np.sin(v)) for v in np.linspace(0, np.pi, 10)], [(x + 0.22, y + 0.10)], winding(x + 0.22, y + 0.10, 0.12, 0.24, 2, down=False)[1:-1], [(x + 0.34, y + 0.06)],
                   [(x + 0.42 - 0.08 * np.cos(v), y + 0.06 - 0.08 * np.sin(v)) for v in np.linspace(0, np.pi / 2, 8)], [(x + 0.56, y - 0.02)]])
    pipe(c, [(x + 0.55, y + 0.12), (x + 0.55, y - 0.24)], 0.09, rim=0.7)
    pipe(c, q, 0.07, rim=0.7)
    ball(c, x - 0.42, y + 0.14, 0.115, loops=5, thick=1.1)


def back(c, x, y):
    pipe(c, [(x - 0.72, y + 0.02), (x + 0.72, y + 0.02)], 0.24, rim=1.0)
    for k, d in enumerate((-0.48, -0.16, 0.16, 0.44)):
        c.arrow((x + d, y + 0.08), (x + d, y + 0.28 - 0.0 * k), color=BLOOD, width=1.6)
    c.arrow((x - 0.62, y + 0.0), (x + 0.64, y + 0.0), color="ink", width=1.0)


def salty(c, x, y):
    slope(c, x - 0.45, x + 0.45, y - 0.24, y + 0.27, n=12)
    pipe(c, [(x - 0.17, y + 0.27), (x - 0.17, y - 0.08), *[(x - 0.05 - 0.12 * np.cos(v), y - 0.08 - 0.10 * np.sin(v)) for v in np.linspace(0, np.pi, 12)], (x + 0.07, y + 0.27)], 0.09, rim=0.8)
    dots(c, [(x + 0.20, y - 0.02), (x + 0.28, y - 0.10), (x + 0.20, y - 0.16), (x + 0.33, y + 0.02), (x - 0.30, y - 0.14), (x - 0.36, y - 0.04)], SALT, 0.02)


def loops(c, x, y):
    for m, word in ((-1, WATER), (1, SALT)):
        a = x + m * 0.36
        t = np.linspace(np.radians(100), np.radians(420), 40)
        c.path(np.stack([a + 0.21 * np.cos(t), y + 0.03 + 0.21 * np.sin(t)], axis=1), color="ink", width=1.4, arrow="->")
        if m < 0:
            c.polygon([(a + 0.08 * np.cos(v), y - 0.01 + 0.08 * np.sin(v)) for v in np.linspace(-3.9, 0.76, 24)] + [(a, y + 0.16)], fill=tint("water", 0.5), color=word, width=0.9)
        else:
            dots(c, [(a - 0.06, y + 0.07), (a + 0.05, y + 0.09), (a, y), (a - 0.08, y - 0.03), (a + 0.08, y - 0.01), (a + 0.01, y - 0.08)], word, 0.024)


def acid(c, x, y):
    c.path([(x - 0.66, y - 0.02), (x + 0.66, y - 0.02)], color="ink", width=1.2)
    box(c, x + 0.06, y - 0.10, x + 0.30, y + 0.06, tint("muted", 0.55), None)
    for k in range(7):
        c.path([(x - 0.66 + 0.22 * k, y - 0.07), (x - 0.66 + 0.22 * k, y + 0.03)], color="ink", width=1.0)
    c.arrow((x - 0.38, y + 0.18), (x + 0.10, y + 0.18), color="ink", width=1.6)
    c.circle((x - 0.44, y - 0.02), 0.045, fill=BLOOD, color="ink", width=0.7)
    say(c, x + 0.50, y + 0.18, "pH")


def machine(c, x, y):
    c.rounded_rect(x - 0.20, y - 0.24, x + 0.20, y + 0.27, 0.05, color="ink", width=1.0, fill=tint("water", 0.86))
    for d in (-0.12, -0.04, 0.04, 0.12):
        c.path([(x + d, y - 0.22), (x + d, y + 0.25)], color=BLOOD, width=1.6)
    c.arrow((x - 0.46, y + 0.20), (x - 0.22, y + 0.20), color=BLOOD, width=1.6)
    c.arrow((x - 0.22, y - 0.17), (x - 0.46, y - 0.17), color=BLOOD, width=1.6)
    c.arrow((x + 0.46, y - 0.17), (x + 0.22, y - 0.17), color=WATER, width=1.6)
    c.arrow((x + 0.22, y + 0.20), (x + 0.46, y + 0.20), color=WATER, width=1.6)


@figure("a2-14-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The fluid: 1 colour, 2 one nephron, 3 out and back. The balance: 4 salt saves water, 5 two hormones, 6 acid. The copy: 7 a kidney made of tubes. "
            "Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The fluid", [("1  colour", tubes), ("2  one nephron", nephron), ("3  out and back", back)]),
              ("The balance", [("4  salt saves water", salty), ("5  two hormones", loops), ("6  acid", acid)]),
              ("The copy", [("7  a kidney of tubes", machine)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.09)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
