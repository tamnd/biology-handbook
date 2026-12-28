"""L5, Chapter 10, fig:l5-10-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _l5_10 import CODE, CLEAR, GREY, MID, PALE, cushion, head, line, moss, mushroom, put, rosette, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.62
COLS = [(0.02, 1.52), (1.84, 3.44), (3.76, W - 0.02)]


def wall(c, x, y):
    for j in range(4):
        for i in range(3):
            a = x - 0.51 + 0.34 * i + (0.0 if j % 2 else -0.12)
            c.polygon([(a, y - 0.32 + 0.16 * j), (a + 0.33, y - 0.32 + 0.16 * j), (a + 0.33, y - 0.17 + 0.16 * j), (a, y - 0.17 + 0.16 * j)], fill=CLEAR, color="muted", width=0.6)
    cushion(c, x - 0.18, y + 0.32, 0.22, 0.13, stalks=3, tufts=50, k=0.7)
    rosette(c, x + 0.08, y + 0.02, 0.17, seed=3, lobes=12, cups=5, k=0.7)


def wet(c, x, y):
    moss(c, put(x - 0.30, y - 0.20, 0.36), open=0.0, fill=PALE, k=0.7)
    c.arrow((x - 0.10, y), (x + 0.12, y), width=1.3)
    moss(c, put(x + 0.36, y - 0.20, 0.36), open=1.0, fill=GREY, k=0.7)


def together(c, x, y):
    rosette(c, x, y, 0.23, seed=6, lobes=14, cups=8, k=0.8)


def air(c, x, y):
    """A trunk with lichens and a clock."""
    c.polygon([(x - 0.46, y - 0.22), (x - 0.42, y + 0.22), (x - 0.12, y + 0.22), (x - 0.08, y - 0.22)], fill=PALE, color="ink", width=0.9)
    for a, b, r in ((-0.33, 0.08, 0.075), (-0.20, -0.09, 0.09)):
        rosette(c, x + a, y + b, r, seed=2, lobes=9, cups=0, k=0.6)
    c.circle((x + 0.30, y), 0.20, fill="white", color="ink", width=1.1)
    for t in range(12):
        a = np.pi * t / 6
        c.path([(x + 0.30 + 0.16 * np.cos(a), y + 0.16 * np.sin(a)), (x + 0.30 + 0.185 * np.cos(a), y + 0.185 * np.sin(a))], color="ink", width=0.7)
    c.path([(x + 0.30, y + 0.13), (x + 0.30, y), (x + 0.38, y - 0.05)], color="accent", width=1.6)


def look(c, x, y):
    mushroom(c, put(x - 0.16, y - 0.24, 0.50), k=0.8, ring=True)
    c.rounded_rect(x + 0.18, y - 0.18, x + 0.44, y + 0.22, 0.03, color="ink", width=1.2, fill="white")
    c.circle((x + 0.31, y + 0.02), 0.07, fill=PALE, color="ink", width=0.8)


def leave(c, x, y):
    mushroom(c, put(x - 0.22, y - 0.24, 0.50), k=0.8)
    for m in (0, 1):
        c.polygon([(x + 0.15 + 0.17 * m, y - 0.20 + 0.10 * m), (x + 0.24 + 0.17 * m, y - 0.20 + 0.10 * m), (x + 0.25 + 0.17 * m, y + 0.00 + 0.10 * m), (x + 0.14 + 0.17 * m, y + 0.00 + 0.10 * m)],
                  fill="accent", color=None)
        c.polygon([(x + 0.155 + 0.17 * m, y - 0.27 + 0.10 * m), (x + 0.235 + 0.17 * m, y - 0.27 + 0.10 * m), (x + 0.235 + 0.17 * m, y - 0.225 + 0.10 * m), (x + 0.155 + 0.17 * m, y - 0.225 + 0.10 * m)],
                  fill="accent", color=None)


@figure("l5-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. One wall: 1 four kinds of growth. Moss and lichen: 2 a moss, dry and wet, 3 a life together, 4 air and "
            "time. Mushroom: 5 how to look, 6 look and leave. Arrows join the groups.")
def chapter_map(c):
    c.view(0, W, 0, H)
    low, top = 0.02, H - 0.28
    groups = [("One wall", [("1  four kinds of growth", wall)]),
              ("Moss and lichen", [("2  a moss, dry and wet", wet), ("3  a life together", together), ("4  air and time", air)]),
              ("Mushroom", [("5  how to look", look), ("6  look and leave", leave)])]
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        gap, n = 0.05, len(boxes)
        high = (top - low - gap * (n - 1)) / n
        for k, (words, icon) in enumerate(boxes):
            y1 = top - k * (high + gap)
            c.rounded_rect(x0, y1 - high, x1, y1, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y1 - high / 2 + 0.10)
            say(c, (x0 + x1) / 2, y1 - high + 0.11, words)
    mid = (low + top) / 2
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
