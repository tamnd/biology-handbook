"""A2, Chapter 4, fig:a2-04-chapter-map. The six sections in three groups."""

import numpy as np

from _a2_04 import BONE, GREY, SHADE, head, long_bone, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75
BW, BH = 1.52, 0.72


def clip(p, y, m):
    out = []
    for a, b in zip(p, np.roll(p, -1, axis=0), strict=True):
        ia, ib = m * (a[1] - y) >= 0, m * (b[1] - y) >= 0
        if ia:
            out.append(a)
        if ia != ib:
            out.append(a + (b - a) * (y - a[1]) / (b[1] - a[1]))
    return np.array(out)


def wet(c, x, y):
    c.polygon(long_bone(x, y - 0.29, y + 0.29, 0.06, 0.12), fill=SHADE, color="ink", width=0.8)


def rings(c, x, y):
    for r in (0.27, 0.20, 0.13):
        c.circle((x, y), r, fill=BONE, color="ink", width=0.6)
    c.circle((x, y), 0.055, fill="ink", color=None)


def crew(c, x, y):
    c.polygon([(x - 0.27, y - 0.26), (x + 0.27, y - 0.26), (x + 0.27, y - 0.10), (x - 0.27, y - 0.10)], fill=BONE, color="ink", width=0.6)
    c.polygon(sh.blob(0.13, 0.12, rough=0, n=40) + [x - 0.13, y - 0.01], fill=SHADE, color="ink", width=0.7)
    for u, v in ((-0.18, 0.02), (-0.10, -0.03), (-0.10, 0.05)):
        c.circle((x + u, y + v), 0.025, fill=GREY, color=None)
    for k in range(3):
        c.rounded_rect(x + 0.03 + 0.085 * k, y - 0.095, x + 0.105 + 0.085 * k, y + 0.03, 0.02, fill="white", color="ink", width=0.6)


def bend(c, x, y):
    p = sh.spline([(x - 0.24, y + 0.02), (x, y - 0.09), (x + 0.24, y + 0.02)], 14)
    c.polygon(sh.tube(p, 0.09), fill=BONE, color="ink", width=0.8)
    c.arrow((x, y + 0.31), (x, y - 0.02), color="accent", width=1.6)


def grow(c, x, y):
    p = long_bone(x, y - 0.29, y + 0.29, 0.06, 0.13)
    c.polygon(p, fill=BONE, color=None)
    for m in (1, -1):
        band = clip(clip(p, y + m * 0.20, -m), y + m * 0.14, m)
        c.polygon(band, fill="accent", color=None)
    c.polygon(p, color="ink", width=0.8)


def ball(c, x, y):
    t = np.radians(np.linspace(185, 355, 30))
    cup = np.vstack([np.stack([x + 0.17 * np.cos(t), y + 0.17 * np.sin(t)], axis=1), np.stack([x + 0.26 * np.cos(t), y + 0.26 * np.sin(t)], axis=1)[::-1]])
    c.polygon(cup + [0, -0.02], fill=SHADE, color="ink", width=0.7)
    c.polygon([(x - 0.05, y), (x + 0.05, y), (x + 0.05, y + 0.31), (x - 0.05, y + 0.31)], fill=BONE, color="ink", width=0.7)
    c.circle((x, y), 0.155, fill=BONE, color="ink", width=0.8)


@figure("a2-04-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Made of: 1 a wet pink bone, 2 a bone cut open. Changing: 3 cells that build and dig, 4 load, 5 growth. "
            "Meeting: 6 joints. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter(c):
    c.view(0, 5.24, 0, 2.7)
    x1, x2, x3 = 0.02, 1.86, 3.70
    for x, words in ((x1, "Made of"), (x2, "Changing"), (x3, "Meeting")):
        head(c, x + BW / 2, 2.58, words)
    boxes = ((x1, 1.63, "1", "wet and pink", wet), (x1, 0.75, "2", "cut open", rings), (x2, 2.02, "3", "build and dig", crew), (x2, 1.19, "4", "load", bend),
             (x2, 0.36, "5", "growth", grow), (x3, 1.19, "6", "joints", ball))
    for x, y, n, words, draw in boxes:
        c.rounded_rect(x, y - BH / 2, x + BW, y + BH / 2, 0.08, fill="white", color="ink", width=0.8)
        draw(c, x + 0.32, y)
        head(c, x + 0.68, y + 0.14, n, pos="right")
        say(c, x + 0.68, y - 0.12, words, pos="right")
    for a, b in ((x1, x2), (x2, x3)):
        c.arrow((a + BW + 0.05, 1.19), (b - 0.05, 1.19), color="accent", width=1.8)
