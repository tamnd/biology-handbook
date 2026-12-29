"""E4, Chapter 7, fig:e4-07-chapter-map (index.md). The seven stops of the chapter in three groups."""

import numpy as np

from _e4_07 import MUD, SAND, SLAB, YELLOW, claw, cap, curve, halkieria, head_shield, leaf, ottoia, paint, ring, say, sh, w
from _e4_07 import FILM, LIVE, head
from bhb.figlib import figure, tint

W, H = w(1), 3.24
BH = 0.88
COLS = [(0.02, 1.66), (1.84, 3.44), (3.62, W - 0.02)]


def tracks(c, x, y):
    c.polygon([(x - 0.55, y - 0.22), (x + 0.55, y - 0.22), (x + 0.55, y + 0.10), (x - 0.55, y + 0.10)], fill=MUD, color=None)
    for k in range(4):
        p = curve([(x - 0.38 + 0.24 * k, y - 0.12), (x - 0.28 + 0.24 * k, y - 0.07), (x - 0.24 + 0.24 * k, y + 0.10)], 6)
        c.path(p, color=tint("membrane", 0.35), width=3.6)
    c.segment((x - 0.55, y + 0.10), (x + 0.55, y + 0.10), color="ink", width=0.8)


def shells(c, x, y):
    paint(c, cap((0, 0), 0.13), x - 0.36, y - 0.04, 1)
    c.polygon(leaf((x - 0.10, y - 0.17), 78, 0.32, 0.17), fill=LIVE["part"], color="ink", width=0.8)
    c.polygon(leaf((x + 0.16, y - 0.17), 70, 0.34, 0.09), fill=LIVE["body"], color="ink", width=0.8)
    c.polygon(leaf((x + 0.40, y - 0.17), 80, 0.36, 0.055, tip=0.25), fill=LIVE["hard"], color="ink", width=0.8)


def hill(c, x, y):
    p = curve([(x - 0.62, y - 0.20), (x - 0.30, y - 0.02), (x - 0.02, y + 0.17), (x + 0.28, y + 0.0), (x + 0.62, y - 0.20)], 8)
    c.polygon(p, fill=YELLOW, color="ink", width=0.8)
    c.polygon(sh.place(head_shield(), (x - 0.06, y - 0.10), 0, 0.36, False), fill="white", color="ink", width=0.8)


def layers(c, x, y):
    for k, f in enumerate((MUD, SAND, MUD)):
        c.polygon([(x - 0.55, y - 0.22 + 0.13 * k), (x + 0.55, y - 0.22 + 0.13 * k), (x + 0.55, y - 0.09 + 0.13 * k), (x - 0.55, y - 0.09 + 0.13 * k)], fill=f, color="ink", width=0.5)
    c.path(curve([(x - 0.30, y - 0.03), (x, y - 0.015), (x + 0.30, y - 0.03)], 6), color="ink", width=2.4)


def parts(c, x, y):
    paint(c, claw((0, 0), 0.36, 40), x - 0.48, y - 0.08, 1)
    paint(c, ring((0, 0), 0.15, 4, 24), x + 0.04, y - 0.03, 1, width=0.6)
    say(c, x + 0.42, y - 0.04, "?")


def tree(c, x, y):
    c.polygon([(x + 0.10, y - 0.13), (x + 0.52, y + 0.02), (x + 0.52, y - 0.24)], fill=tint("plastid", 0.75), color=None)
    for p in ([(x - 0.52, y - 0.06), (x + 0.10, y - 0.13), (x + 0.48, y - 0.02)], [(x + 0.10, y - 0.13), (x + 0.48, y - 0.21)], [(x - 0.32, y - 0.083), (x - 0.06, y + 0.14)], [(x - 0.12, y - 0.105), (x + 0.12, y + 0.10)]):
        c.path(p, color="ink", width=1.4)


def bar(c, x, y):
    c.segment((x - 0.52, y - 0.12), (x + 0.52, y - 0.12), color="ink", width=0.8)
    for k in range(5):
        c.segment((x - 0.52 + 0.26 * k, y - 0.16), (x - 0.52 + 0.26 * k, y - 0.08), color="ink", width=0.8)
    c.polygon([(x - 0.26, y - 0.04), (x + 0.26, y - 0.04), (x + 0.26, y + 0.10), (x - 0.26, y + 0.10)], fill=LIVE["body"], color="ink", width=0.8)


GROUPS = [
    ("before the bodies", [(tracks, "1", "tracks"), (shells, "2", "small shells")]),
    ("the bodies", [(hill, "3", "a hill in China"), (layers, "4", "mud that seals"), (parts, "5", "wrong pictures")]),
    ("what it means", [(tree, "6", "stem and crown"), (bar, "7", "how long, and why")]),
]


@figure("e4-07-chapter-map", size=(W, H), aspect="equal",
        alt="A map with seven numbered boxes in three groups: before the bodies, with tracks and small shells; the bodies, with a hill in China, mud that seals, and wrong pictures; what it means, with stem and crown, and how long and why. Arrows lead from group to group.")
def chapter_map(c):
    c.view(0, W, 0, H)
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, GROUPS):
        head(c, (x0 + x1) / 2, H - 0.13, name)
        n = len(boxes)
        for k, (icon, num, words) in enumerate(boxes):
            y = mid + (n - 1) * 0.485 - 0.97 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, fill="white", color="muted", width=0.9)
            icon(c, (x0 + x1) / 2 + 0.06, y + 0.14)
            c.text((x0 + 0.13, y + BH / 2 - 0.15), "\\strut \\textbf{" + num + "}")
            say(c, (x0 + x1) / 2, y - 0.31, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.01, mid), (b - 0.01, mid), color="ink", width=1.4)
