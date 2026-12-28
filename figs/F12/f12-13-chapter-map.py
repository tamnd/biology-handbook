"""F12, Chapter 13, fig:f12-13-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _f12_13 import COURSE, GREY, PALE, RED, SOFT, crumpled, cup, face, germ, hair, head, line, put, say, thermometer, tissue_box, w
from bhb.figlib import figure

W, H = w(1), 2.60
BH = 1.02
COLS = [(0.02, 1.62), (1.86, 3.44), (3.68, W - 0.02)]


def days(c, x, y):
    pts = [(x - 0.62 + 1.24 * (d - 1) / 9, y + 0.24 - 0.46 * v) for d, v in COURSE]
    c.segment((x - 0.66, y + 0.24), (x + 0.66, y + 0.24), color="muted", width=0.8)
    line(c, *pts, color="accent", width=1.8)


def nose(c, x, y):
    q = put(x + 0.10, y, 0.60)
    face(c, q, "shut", 0.8)
    hair(c, q, SOFT, k=0.8)
    crumpled(c, x - 0.26, y - 0.18, 1.15)


def lock(c, x, y):
    """A key, and a door without a keyhole."""
    c.polygon([(x + 0.10, y - 0.30), (x + 0.52, y - 0.30), (x + 0.52, y + 0.30), (x + 0.10, y + 0.30)], fill=RED, color="ink", width=1.0)
    germ(c, x + 0.31, y + 0.02, 0.14, 0.6)
    key(c, x - 0.62, y + 0.0, 0.52)


def key(c, x, y, s):
    c.circle((x + 0.13 * s / 0.52, y), 0.11 * s / 0.52, fill="white", color="ink", width=2.0)
    a, b = x + 0.24 * s / 0.52, x + s * 1.15
    c.segment((a, y), (b, y), color="ink", width=2.2)
    for u in (0.03, 0.12):
        c.segment((b - u, y), (b - u, y - 0.10), color="ink", width=2.0)


def heat(c, x, y):
    thermometer(c, x - 0.10, y - 0.07, y + 0.17, 37, 39, wide=0.12, k=0.9)
    c.arrow((x + 0.26, y - 0.12), (x + 0.26, y + 0.20), color="accent", width=1.8)


def ship(c, x, y):
    """An island with a hut, and a ship that comes."""
    c.polygon([(x - 0.68, y - 0.22), (x - 0.62, y - 0.10), (x - 0.42, y + 0.02), (x - 0.18, y - 0.02), (x - 0.02, y - 0.14), (x + 0.02, y - 0.22)], fill=PALE, color="ink", width=0.9)
    c.polygon([(x - 0.46, y + 0.0), (x - 0.24, y + 0.0), (x - 0.24, y + 0.12), (x - 0.46, y + 0.12)], fill="white", color="ink", width=0.9)
    c.polygon([(x - 0.50, y + 0.12), (x - 0.20, y + 0.12), (x - 0.35, y + 0.25)], fill=RED, color="ink", width=0.9)
    c.polygon([(x + 0.20, y - 0.10), (x + 0.68, y - 0.10), (x + 0.60, y - 0.22), (x + 0.28, y - 0.22)], fill=GREY, color="ink", width=0.9)
    c.polygon([(x + 0.32, y - 0.10), (x + 0.54, y - 0.10), (x + 0.54, y + 0.01), (x + 0.32, y + 0.01)], fill="white", color="ink", width=0.8)
    c.polygon([(x + 0.41, y + 0.01), (x + 0.50, y + 0.01), (x + 0.50, y + 0.14), (x + 0.41, y + 0.14)], fill=RED, color="ink", width=0.8)
    t = np.linspace(0, 1, 60)
    c.path(np.stack([x - 0.70 + 1.42 * t, y - 0.25 + 0.018 * np.sin(2 * np.pi * 8 * t)], axis=1), color="ink", width=0.9)


def care(c, x, y):
    c.segment((x - 0.62, y - 0.26), (x + 0.62, y - 0.26), color="ink", width=1.6)
    tissue_box(c, x - 0.26, y - 0.24, 1.25)
    cup(c, x + 0.28, y - 0.24, 1.25, steam=True)


@figure("f12-13-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. The cold: 1 day by day, 2 the body's own answer. The visitor and the heat: 3 the wrong lock, 4 the thermostat. The house: 5 wet feet, "
            "6 care and help. Arrows lead from group to group. Each box holds a small picture.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("The cold", [("1  day by day", days), ("2  the body's answer", nose)]),
              ("The visitor, the heat", [("3  the wrong lock", lock), ("4  the thermostat", heat)]),
              ("The house", [("5  wet feet", ship), ("6  care and help", care)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.565 - 1.13 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.37, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
