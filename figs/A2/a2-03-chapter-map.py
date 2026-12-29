"""A2, Chapter 3, fig:a2-03-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np
from _a2_03 import BLOOD, DERMIS, FAT, FIBRE, HORN, MELANIN, NUC, WATERP, arms, coil, darker, drop, head, oval, say, w

from bhb.figlib import figure, tint

W, H = w(1), 3.12
BH = 0.86
COLS = [(0.02, 1.70), (1.92, 3.52), (3.74, W - 0.02)]
EPI = "#E3C48F"


def box(c, x0, y0, x1, y1, fill, color="ink", width=0.8):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


def block(c, x, y):
    box(c, x - 0.5, y - 0.20, x + 0.5, y - 0.08, FAT)
    box(c, x - 0.5, y - 0.08, x + 0.5, y + 0.18, DERMIS)
    box(c, x - 0.5, y + 0.18, x + 0.5, y + 0.23, EPI)
    c.path([(x - 0.12, y - 0.04), (x - 0.20, y + 0.23), (x - 0.24, y + 0.32)], color=MELANIN, width=1.8)


def four(c, x, y):
    for k in range(4):
        x0 = x - 0.70 + 0.36 * k
        box(c, x0, y - 0.14, x0 + 0.30, y + 0.18, "white", width=0.7)
    for i in range(3):
        for j in range(3):
            box(c, x - 0.70 + 0.10 * i, y - 0.14 + 0.107 * j, x - 0.60 + 0.10 * i, y - 0.033 + 0.107 * j, EPI, "membrane", 0.5)
    for v in (-0.08, 0.0, 0.08):
        c.spline([(x - 0.32, y + v), (x - 0.24, y + v + 0.05), (x - 0.15, y + v), (x - 0.06, y + v + 0.05)], color=FIBRE, width=1.6)
    for v in (-0.12, -0.02, 0.08):
        box(c, x + 0.03, y + v, x + 0.31, y + v + 0.08, tint("energy", 0.75), BLOOD, 0.7)
    n = (x + 0.46, y + 0.04)
    for t in np.linspace(0.6, 5.7, 6):
        c.path([n, (n[0] + 0.075 * np.cos(t), n[1] + 0.10 * np.sin(t))], color="dna", width=0.9)
    c.path([n, (x + 0.67, y - 0.08)], color="dna", width=1.2)
    c.polygon(oval(*n, 0.035), fill=NUC, color="dna", width=0.7)


def rising(c, x, y):
    for row, (h, n) in enumerate(((0.17, 6), (0.12, 5), (0.08, 4))):
        y0 = y - 0.20 + (0, 0.17, 0.29)[row]
        for k in range(n):
            box(c, x - 0.45 + 0.9 * k / n, y0, x - 0.45 + 0.9 * (k + 1) / n, y0 + h, EPI, "membrane", 0.6)
            c.polygon(oval(x - 0.45 + 0.9 * (k + 0.5) / n, y0 + h / 2, 0.04, h * 0.25), fill=NUC, color=None)
    for k in range(3):
        box(c, x - 0.45, y + 0.17 + 0.03 * k, x + 0.45, y + 0.20 + 0.03 * k, HORN, "membrane", 0.5)
    c.arrow((x + 0.60, y - 0.20), (x + 0.60, y + 0.26), color="ink", width=1.5)


def shades(c, x, y):
    a = arms()
    for k in range(10):
        box(c, x - 0.60 + 0.12 * k, y - 0.13, x - 0.48 + 0.12 * k, y + 0.17, a[min(99, 11 * k)][1], None)
    c.path([(x - 0.60, y - 0.13), (x + 0.60, y - 0.13), (x + 0.60, y + 0.17), (x - 0.60, y + 0.17), (x - 0.60, y - 0.13)], color="ink", width=0.8)


def sweat(c, x, y):
    e = darker("#2493B8", 0.2)
    box(c, x - 0.45, y - 0.22, x + 0.45, y + 0.10, DERMIS)
    box(c, x - 0.45, y + 0.10, x + 0.45, y + 0.15, EPI)
    q = coil(x - 0.05, y - 0.10, 0.17, 0.09, turns=3)
    duct = [tuple(q[-1]), (x + 0.16, y - 0.02), (x + 0.10, y + 0.06), (x + 0.12, y + 0.15)]
    c.path(q, color=e, width=2.2)
    c.spline(duct, color=e, width=1.6)
    c.polygon(drop(x + 0.12, y + 0.20, 0.05), fill=WATERP, color=e, width=0.8)


def cut(c, x, y):
    box(c, x - 0.55, y - 0.22, x + 0.55, y + 0.12, DERMIS)
    box(c, x - 0.55, y + 0.12, x + 0.55, y + 0.19, EPI)
    c.polygon([(x - 0.14, y + 0.19), (x - 0.07, y - 0.14), (x + 0.07, y - 0.14), (x + 0.14, y + 0.19), (x, y + 0.23)], fill=tint("energy", 0.42), color=BLOOD, width=0.8)
    for m in (-1, 1):
        c.arrow((x + m * 0.46, y + 0.30), (x + m * 0.16, y + 0.30), color="ink", width=1.2)


@figure("a2-03-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The build: 1 a block of skin, 2 four tissues. The work: 3 a wall renewed, 4 colour and sun, 5 sweat and heat. The repair: 6 a cut closes. "
            "Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The build", [("1  a block of skin", block), ("2  four tissues", four)]),
              ("The work", [("3  a wall renewed", rising), ("4  colour and sun", shades), ("5  sweat and heat", sweat)]),
              ("The repair", [("6  a cut closes", cut)])]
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
