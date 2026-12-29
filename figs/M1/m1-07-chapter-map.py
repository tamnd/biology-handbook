"""M1, Chapter 7, fig:m1-07-chapter-map. The seven sections in three groups."""

import math

from _m1_07 import head, inch, jelly, ring_oh, rod, rope, say, sheets, tendon, tint, w
from bhb.figlib import figure

W, H = w(1), 3.60
COLS = [(0.02, 1.55), (1.88, 3.41), (3.74, 5.27)]
BH = 0.70
PITCH = 0.82


def question(c, x, y):
    tendon(c, x - 0.40, y, 0.45)
    jelly(c, x + 0.36, y - 0.08, 0.72)


def strands(c, x, y):
    rope(c, x - 0.55, x + 0.55, y, 0.075, 0.62, 1, width=3.4)


def rods(c, x, y):
    for k in range(3):
        rod(c, x - 0.60 + 0.16 * k, x + 0.26 + 0.16 * k, y + 0.12 * (1 - k), 0.040, 0.07)


def heat(c, x, y):
    ring_oh(c, x - 0.28, y)
    c.rounded_rect(x + 0.37, y - 0.10, x + 0.45, y + 0.19, 0.04, fill="white", color="ink", width=1.0)
    c.circle((x + 0.41, y - 0.11), 0.065, fill="accent", color="ink", width=1.0)
    c.path([(x + 0.41, y - 0.08), (x + 0.41, y + 0.07)], color="accent", width=2.4)


def orange(c, x, y):
    c.circle((x, y), 0.19, fill=tint("rna", 0.55), color="rna", width=1.2)
    c.circle((x, y), 0.15, fill=tint("rna", 0.85), color="rna", width=0.6)
    for k in range(8):
        a = math.pi * k / 4
        c.path([(x, y), (x + 0.15 * math.cos(a), y + 0.15 * math.sin(a))], color="rna", width=0.9)


def coils(c, x, y):
    rope(c, x - 0.55, x + 0.55, y, 0.085, 0.95, -1, [tint("ink", 0.15), tint("ink", 0.60)], 4.6, 0.9, start=30)


@figure("m1-07-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups. The question: 1 tendon and jelly. Collagen: 2 three strands, 3 from cell to tendon, 4 hydroxyl and heat, "
            "5 vitamin C. Hair and silk: 6 keratin coils, 7 silk sheets. Each box holds a small picture. Arrows lead from group to group.")
def chapter_map(c):
    inch(c, W, H)
    groups = [("The question", [("1  tendon and jelly", question)]),
              ("Collagen", [("2  three strands", strands), ("3  from cell to tendon", rods), ("4  hydroxyl and heat", heat), ("5  vitamin C", orange)]),
              ("Hair and silk", [("6  keratin coils", coils), ("7  silk sheets", lambda c, x, y: sheets(c, x, y))])]
    mid = (H - 0.26) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        n = len(boxes)
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + ((n - 1) / 2 - k) * PITCH
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.12)
            say(c, (x0 + x1) / 2, y - 0.23, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.04, mid), (b - 0.04, mid), color="ink", width=1.6)
