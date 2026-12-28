"""L5, Chapter 11, fig:l5-11-chapter-map (index.md). Eight stops in two rows, with a small picture for each."""

import numpy as np

from _l5_11 import CODE, AIR, GREY, LEAF, MUD, PALE, RED, SHADE, STEM, WATER, closed, dragonfly, flea, head, line, mosquito, plant, put, say, tray, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.92
BW, BH, GAP = 1.16, 1.12, (w(1) - 4 * 1.16 - 0.04) / 3


def white(c, x, y):
    tray(c, x, y - 0.04, 0.80, 0.15)
    for a, b in ((-0.18, 0.02), (0.02, 0.035), (0.17, 0.015)):
        c.circle((x + a, y + b + 0.06), 0.014, fill="ink", color=None)


def places(c, x, y):
    c.polygon([(x - 0.42, y - 0.22), (x + 0.42, y - 0.22), (x + 0.42, y + 0.16), (x - 0.42, y + 0.16)], fill=WATER, color=None)
    c.polygon([(x - 0.42, y - 0.24), (x + 0.42, y - 0.24), (x + 0.42, y - 0.14), (x - 0.42, y - 0.18)], fill=MUD, color=None)
    c.path([(x - 0.42, y + 0.16), (x + 0.42, y + 0.16)], color="water", width=1.8)
    plant(c, x + 0.22, y - 0.16, y + 0.13, 0.0, n=5, size=0.09, k=0.7)
    flea(c, put(x - 0.18, y + 0.0, 0.16), 0.4, inner=False)


def breathe(c, x, y):
    c.polygon([(x - 0.42, y - 0.24), (x + 0.42, y - 0.24), (x + 0.42, y + 0.18), (x - 0.42, y + 0.18)], fill=WATER, color=None)
    c.path([(x - 0.42, y + 0.18), (x + 0.42, y + 0.18)], color="water", width=1.8)
    mosquito(c, put(x - 0.20, y - 0.02, 0.40), 0.5)
    for a, b, r in ((0.12, -0.12, 0.045), (0.22, -0.02, 0.055), (0.13, 0.08, 0.04)):
        c.circle((x + a, y + b), r, fill="white", color="water", width=1.0)


def key(c, x, y):
    c.path([(x - 0.44, y), (x - 0.22, y)], color="ink", width=1.3)
    for m in (1, -1):
        c.path([(x - 0.22, y), (x - 0.22, y + 0.12 * m), (x + 0.08, y + 0.12 * m)], color="ink", width=1.3)
        for n in (1, -1):
            c.path([(x + 0.08, y + 0.12 * m), (x + 0.08, y + (0.12 * m + 0.06 * n)), (x + 0.36, y + (0.12 * m + 0.06 * n))], color="ink", width=1.1)
            c.circle((x + 0.40, y + 0.12 * m + 0.06 * n), 0.036, fill=GREY, color="ink", width=0.5)


def score(c, x, y):
    for i, (n, v) in enumerate(((10, 0.36), (5, 0.20), (1, 0.05))):
        a = x - 0.28 + 0.28 * i
        c.polygon([(a - 0.09, y - 0.22), (a + 0.09, y - 0.22), (a + 0.09, y - 0.22 + v), (a - 0.09, y - 0.22 + v)], fill="accent" if i == 0 else PALE, color="ink", width=0.8)
    c.path([(x - 0.44, y - 0.22), (x + 0.44, y - 0.22)], color="ink", width=1.0)


def boot(c, x, y):
    p = [(-0.12, 0.24), (0.06, 0.24), (0.07, -0.02), (0.24, -0.09), (0.27, -0.20), (-0.13, -0.20), (-0.10, 0.0)]
    c.polygon(np.array(p) + [x - 0.14, y], fill=GREY, color="ink", width=1.0)
    c.path(np.array([(-0.14, -0.22), (0.29, -0.22)]) + [x - 0.14, y], color="ink", width=2.2)
    for a, b in ((0.26, 0.12), (0.36, 0.0), (0.30, -0.14)):
        q = closed((0, 0.07), (0.04, 0.0), (0.0, -0.035), (-0.04, 0.0), n=6) + np.array([x + a, y + b])
        c.polygon(q, fill=AIR, color="water", width=0.7)


def scales(c, x, y):
    for r, col in ((0.24, WATER), (0.155, PALE), (0.075, "white")):
        c.circle((x, y), r, fill=col, color="ink", width=0.9)
    c.circle((x, y), 0.02, fill="accent", color=None)


def wrong(c, x, y):
    q = closed((0, 0.25), (0.12, 0.06), (0.14, -0.08), (0.0, -0.21), (-0.14, -0.08), (-0.12, 0.06), n=8) + np.array([x, y])
    c.polygon(q, fill=WATER, color="water", width=1.4)
    for m in (1, -1):
        c.segment((x - 0.22, y - 0.19 * m), (x + 0.22, y + 0.19 * m), color="accent", width=2.4)


@figure("l5-11-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops in two rows. The first row, look: 1, a white tray; 2, places in a pond; 3, ways to breathe; 4, a key for the tray. The second row, judge: 5, a"
            " score for the pond; 6, clean and dry; 7, across scales; 8, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    rows = [("Look", [("1  a white", "tray", white), ("2  places", "in a pond", places), ("3  ways to", "breathe", breathe), ("4  a key for", "the tray", key)]),
            ("Judge", [("5  a score for", "the pond", score), ("6  clean", "and dry", boot), ("7  across", "scales", scales), ("8  wrong", "ideas", wrong)])]
    for r, (name, boxes) in enumerate(rows):
        y1 = H - 0.26 - r * 1.44
        head(c, 0.06, y1 + 0.13, name, "right")
        for i, (one, two, icon) in enumerate(boxes):
            x0 = 0.02 + i * (BW + GAP)
            c.rounded_rect(x0, y1 - BH, x0 + BW, y1, 0.08, color="muted", width=0.8, fill="white")
            icon(c, x0 + BW / 2, y1 - 0.36)
            say(c, x0 + BW / 2, y1 - 0.77, one)
            say(c, x0 + BW / 2, y1 - 0.95, two)
            if i:
                c.arrow((x0 - GAP + 0.015, y1 - BH / 2), (x0 - 0.01, y1 - BH / 2), color="ink", width=1.4)
