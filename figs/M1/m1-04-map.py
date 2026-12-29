"""M1, Chapter 4, fig:m1-04-map (index.md). Seven sections in three groups, with a small picture for each."""

import numpy as np

from _m1_04 import GREY, PLATE, SIDE, head, inch, paper, say, small_helix, small_sheet, small_turn
from bhb.figlib import figure

W, H = 5.29, 3.12
BH = 0.86
COLS = [(0.02, 1.66), (1.86, 3.44), (3.64, W - 0.02)]


def plate(c, x, y):
    c.rounded_rect(x - 0.46, y - 0.20, x + 0.46, y + 0.22, 0.05, fill=PLATE, color=None)
    p = [np.array(q) + [x, y] for q in ((-0.40, -0.02), (-0.10, 0.08), (0.10, -0.08), (0.40, 0.03))]
    c.path(p[:2], width=1.6)
    c.path(p[1:3], width=2.4, color="accent")
    c.path(p[2:], width=1.6)
    c.path([p[1], p[1] + [0.03, 0.10]], width=1.6)
    c.circle(p[1] + [0.03, 0.10], 0.042, fill="white", color="ink")
    c.circle(p[2], 0.042, fill="ink", color="ink")


def hinges(c, x, y):
    c.path([(x, y), (x - 0.50, y - 0.18), (x - 0.62, y + 0.08), (x - 0.12, y + 0.22)], closed=True, fill=PLATE, color=GREY, width=0.7)
    c.path([(x, y), (x + 0.50, y - 0.18), (x + 0.62, y + 0.08), (x + 0.12, y + 0.22)], closed=True, fill=PLATE, color=GREY, width=0.7)
    c.circle((x, y), 0.05, fill="white", color="ink", width=1.0)
    for m in (-1, 1):
        t = np.radians(np.linspace(-140, 120, 30))
        c.path([(x + m * 0.17 + 0.035 * np.cos(a), y + 0.02 + 0.11 * np.sin(a)) for a in t], color="accent", width=1.1, arrow="->")


def beads(c, x, y):
    p = [(x - 0.45 + 0.18 * k, y + (0.05 if k % 2 else -0.05)) for k in range(6)]
    c.path(p, width=1.6)
    for k, q in enumerate(p):
        m = 1 if k % 2 else -1
        c.segment(q, (q[0], q[1] + 0.12 * m), color=GREY, width=1.0)
        c.circle((q[0], q[1] + 0.15 * m), 0.052, fill="accent!45" if k % 2 else SIDE, color="accent" if k % 2 else GREY, width=0.8)


@figure("m1-04-map", size=(W, H), alt="A map with seven numbered boxes in three groups. The plate: 1 a flat bond, 2 two angles. The shapes: 3 the helix, 4 the sheet, 5 the turns. The chain: 6 which "
        "residue where, 7 a paper helix. Arrows lead from the first group to the second and from the second to the third. Each box holds a small picture.")
def chapter_map(c):
    inch(c)
    c.view(0, W, 0, H)
    groups = [("The plate", [("1  a flat bond", plate), ("2  two angles", hinges)]),
              ("The shapes", [("3  the helix", lambda c, x, y: small_helix(c, (x, y), 0.052)), ("4  the sheet", lambda c, x, y: small_sheet(c, (x, y), 0.041)),
                              ("5  the turns", lambda c, x, y: small_turn(c, (x, y), 0.95))]),
              ("The chain", [("6  which one where", beads), ("7  a paper helix", lambda c, x, y: paper(c, (x - 0.45, y - 0.16), 0.042, 6, half=1.7, width=0.9, dot=0.022))])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + (n - 1) * 0.47 - 0.94 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.03, mid), (b - 0.03, mid), color="ink", width=1.6)
