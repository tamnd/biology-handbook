"""P1, Chapter 2, fig:p1-02-chapter-map (index.md). Six sections with a small picture for each."""

import numpy as np

from _p1_02 import EDGE, RED, SAP, cell, chloro, lettuce, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.05
BW, BH = 1.10, 0.92
MID = H / 2


def limp(c, x, y):
    lettuce(c, [(x - 0.42, y - 0.20), (x - 0.22, y + 0.12), (x + 0.08, y + 0.18), (x + 0.28, y - 0.02), (x + 0.32, y - 0.26)], 0.30, limp=True, veins=0, tuck=0.5)


def wall(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.17, x + 0.42, y + 0.17, 0.09, fill=tint("wall", 0.80), color=EDGE, width=1.4)
    for u in np.linspace(-0.32, 0.32, 9):
        c.segment((x + u - 0.015, y - 0.17), (x + u + 0.015, y + 0.17), color=EDGE, width=1.1)


def vacuole(c, x, y):
    cell(c, x - 0.40, y - 0.19, x + 0.40, y + 0.19, coat=0.055)


def plastids(c, x, y):
    chloro(c, x - 0.30, y, 0.17, 20)
    c.polygon(oval(x + 0.03, y, 0.12, 0.09), fill="white", color="ink", width=0.8)
    c.polygon(oval(x + 0.02, y, 0.06, 0.045), fill=tint("ink", 0.80), color="ink", width=0.5)
    c.polygon(oval(x + 0.34, y, 0.14, 0.09, -15), fill=RED, color="ink", width=0.8)


def turgor(c, x, y):
    c.rounded_rect(x - 0.40, y - 0.20, x + 0.40, y + 0.20, 0.10, fill=SAP, color=EDGE, width=2.0)
    for u, v in ((-1, 0), (1, 0)):
        c.arrow((x + 0.12 * u, y), (x + 0.35 * u, y), color="ink", width=1.3)
    for v in (-1, 1):
        c.arrow((x, y + 0.04 * v), (x, y + 0.17 * v), color="ink", width=1.3)


def growing(c, x, y):
    for k, h in enumerate((0.11, 0.21, 0.40)):
        u = x - 0.32 + 0.32 * k
        c.rounded_rect(u - 0.075, y - 0.21, u + 0.075, y - 0.21 + h, 0.03, fill=SAP, color=EDGE, width=1.4)


@figure("p1-02-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes. Box 1, a limp leaf, leads to three boxes in the middle: 2 the wall, 3 the vacuole and 5 plastids. Boxes 2 and 3 lead to box "
            "4, turgor, and box 4 leads to box 6, growing. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x1, x2, x4, x6 = 0.57, 1.97, 3.35, W - 0.58
    top, low = MID + 1.02, MID - 1.02
    boxes = [(x1, MID, "1  a limp leaf", limp), (x2, top, "2  the wall", wall), (x2, MID, "3  the vacuole", vacuole), (x2, low, "5  plastids", plastids),
             (x4, (top + MID) / 2, "4  turgor", turgor), (x6, (top + MID) / 2, "6  growing", growing)]
    for x, y, words, icon in boxes:
        c.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
        icon(c, x, y + 0.12)
        say(c, x, y - 0.33, words)
    g = 0.05
    for (xa, ya), (xb, yb) in (((x1, MID + 0.25), (x2, top - 0.2)), ((x1, MID), (x2, MID)), ((x1, MID - 0.25), (x2, low + 0.2)), ((x2, top - 0.1), (x4, (top + MID) / 2 + 0.15)),
                               ((x2, MID + 0.1), (x4, (top + MID) / 2 - 0.15)), ((x4, (top + MID) / 2), (x6, (top + MID) / 2))):
        c.arrow((xa + BW / 2 + g, ya), (xb - BW / 2 - g, yb), color="ink", width=1.4)
