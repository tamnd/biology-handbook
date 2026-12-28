"""F12, Chapter 10, fig:f12-10-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _f12_10 import BLUE, DARK, GREY, RED, SAND, box, cat, closed, field, head, nose_down, oval, put, say, shark, shoe, tint, w
from bhb.figlib import figure

W, H = w(1), 2.36
BH = 0.92
COLS = [(0.02, 1.62), (1.86, 3.46), (3.70, W - 0.02)]


def lamps(c, x, y):
    c.polygon(box(x - 0.42, y - 0.27, x + 0.42, y + 0.30), fill=DARK, color="ink", width=0.8)
    for m in (1, -1):
        c.polygon(oval(x + m * 0.16, y + 0.03, 0.10, 0.09, 30), fill="#D9F09A", color=None)
        c.polygon(oval(x + m * 0.16, y + 0.03, 0.045, 0.055, 20), fill="white", color=None)


def nose(c, x, y):
    nose_down(c, put(x + 0.02, y - 0.22, 0.46), k=0.75)
    for i in range(3):
        shoe(c, x + 0.20 + 0.19 * i, y - 0.18 + 0.05 * (i % 2), 0.17, -86, tint("ink", 0.7 - 0.2 * i), left=bool(i % 2))


def ear(c, x, y):
    c.polygon(closed((x - 0.42, y - 0.24), (x - 0.50, y + 0.04), (x - 0.38, y + 0.30), (x - 0.20, y + 0.10), (x - 0.12, y - 0.24)), fill=RED, color="ink", width=1.0)
    c.polygon(closed((x - 0.35, y - 0.18), (x - 0.42, y + 0.04), (x - 0.36, y + 0.20), (x - 0.26, y + 0.04), (x - 0.22, y - 0.18)), fill=tint("accent", 0.80), color=None)
    t = np.linspace(0, 1, 90)
    c.path([(x + 0.02 + 0.62 * u, y + 0.02 + 0.15 * np.sin(2 * np.pi * (1.0 * u + 4.2 * u * u))) for u in t], color="ink", width=1.4)


def cards(c, x, y):
    for i, g in enumerate((0.92, 0.70, None, 0.48, 0.12)):
        a = x - 0.63 + 0.255 * i
        c.polygon(box(a, y - 0.13, a + 0.235, y + 0.12), fill=BLUE if g is None else tint("ink", g), color="ink", width=0.7)


def sea(c, x, y):
    c.polygon(box(x - 0.62, y - 0.27, x + 0.62, y - 0.13), fill=SAND, color=None)
    field(c, x + 0.36, y - 0.22, (0.14, 0.24), 0.8)
    shark(c, put(x - 0.16, y + 0.10, 0.80, -20), k=0.8)


def house(c, x, y):
    c.polygon(box(x - 0.30, y - 0.27, x + 0.30, y + 0.06), fill="white", color="ink", width=1.1)
    c.polygon([(x - 0.40, y + 0.05), (x, y + 0.32), (x + 0.40, y + 0.05)], fill=GREY, color="ink", width=1.1)
    cat(c, put(x + 0.13, y - 0.26, 0.27), fill=RED, k=0.55, eyes="white")
    c.polygon(box(x - 0.22, y - 0.27, x - 0.07, y - 0.03), fill=GREY, color="ink", width=0.8)


@figure("f12-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Seeing and smelling: 1 two lamps, 2 the dog's street. Hearing and asking: 3 too high for us, 4 the blue card. Beyond us and home: 5 a sense we "
            "lack, 6 at home. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Eye and nose", [("1  two lamps", lamps), ("2  the dog's street", nose)]),
              ("Ear and question", [("3  too high for us", ear), ("4  the blue card", cards)]),
              ("Beyond, and home", [("5  a sense we lack", sea), ("6  at home", house)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.51 - 1.02 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.10)
            say(c, (x0 + x1) / 2, y - 0.33, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
