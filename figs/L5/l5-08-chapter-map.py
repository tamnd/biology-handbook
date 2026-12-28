"""L5, Chapter 8, fig:l5-08-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _l5_08 import CLAY, CODE, DARK, GREY, LIGHT, PALE, RED, SHADE, SOIL, beetle, fly, grass, head, lamp, line, moth, oval, put, rect, say, shield_bug, w, woodlouse  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.42
COLS = [(0.02, 1.62), (1.84, 3.44), (3.66, W - 0.02)]
BW, BH = 1.60, 0.66


def pot(c, x, y):
    c.segment((x - 0.62, y - 0.14), (x + 0.62, y - 0.14), color="ink", width=1.0)
    q = put(x + 0.30, y - 0.13, 0.34, -35)
    c.polygon(q([(-0.8, 0), (-0.98, 0.95), (0.18, 0.95), (0, 0)]), fill=CLAY, color="ink", width=0.9)
    woodlouse(c, x - 0.28, y - 0.075, 0.26, front=DARK, back=DARK, width=0.25)


def marks(c, x, y):
    beetle(c, put(x - 0.30, y - 0.01, 0.36), 0.42, hot=("line",))
    shield_bug(c, put(x + 0.30, y - 0.01, 0.36), 0.42, hot=("cross",))


def stop(c, x, y):
    """A stair of ranks; the name stops on the second step."""
    for k in range(4):
        rect(c, x - 0.56 + 0.28 * k, y - 0.16, x - 0.28 + 0.28 * k, y - 0.10 + 0.07 * k, fill=SHADE if k < 2 else "white", color="ink", width=0.8)
    fly(c, put(x - 0.15, y + 0.08, 0.17), 0.32)
    c.segment((x + 0.0, y - 0.03), (x + 0.0, y + 0.20), color="accent", width=2.2)


def net(c, x, y):
    grass(c, x - 0.60, x + 0.62, y - 0.17, 0.24, n=24, k=0.8)
    c.segment((x + 0.56, y + 0.22), (x + 0.02, y + 0.10), color="ink", width=1.8)
    c.polygon([(x - 0.02, y + 0.21), (x - 0.42, y + 0.03), (x - 0.47, y - 0.06), (x - 0.36, y - 0.08), (x + 0.04, y - 0.02)], fill="white", color="ink", width=0.9)
    c.polygon(oval(x + 0.01, y + 0.095, 0.035, 0.12), fill=PALE, color="ink", width=1.1)


def cup(c, x, y):
    c.polygon([(x - 0.62, y + 0.03), (x - 0.13, y + 0.03), (x - 0.11, y - 0.19), (x + 0.11, y - 0.19), (x + 0.13, y + 0.03), (x + 0.62, y + 0.03), (x + 0.62, y - 0.22),
               (x - 0.62, y - 0.22)], fill=SOIL, color=None)
    c.path([(x - 0.13, y + 0.03), (x - 0.11, y - 0.19), (x + 0.11, y - 0.19), (x + 0.13, y + 0.03)], color="ink", width=1.5)
    rect(c, x - 0.26, y + 0.12, x + 0.26, y + 0.17, fill=CLAY, color="ink", width=0.8)
    for m in (1, -1):
        c.circle((x + 0.21 * m, y + 0.075), 0.04, fill=GREY, color=None)
    beetle(c, put(x - 0.42, y + 0.07, 0.20, -90), 0.3)


def sheet(c, x, y):
    rect(c, x - 0.42, y - 0.17, x + 0.12, y + 0.22, fill="white", color="ink", width=1.0)
    for a, b in ((-0.28, 0.10), (-0.04, 0.03), (-0.24, -0.08)):
        moth(c, put(x + a, y + b, 0.15), 0.3, fill=GREY, spots=False)
    lamp(c, x + 0.38, y - 0.17, 0.75, 0.8)


@figure("l5-08-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Name: 1 under the pot, 2 one mark each, 3 where to stop. Look: 4 walk, beat, sweep. Set out: 5 a cup, 6 a white sheet. "
            "Arrows join the groups.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Name", [("1  under the pot", pot), ("2  one mark each", marks), ("3  where to stop", stop)]), ("Look", [("4  walk, beat, sweep", net)]),
              ("Set out", [("5  a cup", cup), ("6  a white sheet", sheet)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        n = len(boxes)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.72 * ((n - 1) / 2 - k)
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.085)
            say(c, (x0 + x1) / 2, y - 0.225, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="ink", width=1.6)
