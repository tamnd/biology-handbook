"""E1, Chapter 10, fig:e1-10-chapter-map (index.md). The path of the chapter: seven stops in two rows, each with an
icon that the chapter draws again later. Our own drawing."""

import math

from _e1_10 import CODE, GREY, block, female, lizard, male, sheet, snail, w, words  # noqa: F401
from bhb.figlib import figure

def striped(c, x, y):
    lizard(c, x - 0.12, y, 0.62, "stripes", turn=90, width=0.6)


def sons(c, x, y):
    for x0, second in ((x - 0.5, female), (x + 0.5, male)):
        for dx in (-0.22, 0.22):
            c.segment((x0, y + 0.3), (x0 + dx, y - 0.28), color="muted", width=0.8)
        female(c, x0, y + 0.3, 0.11, "accent")
        female(c, x0 - 0.22, y - 0.28, 0.11, "accent")
        if second is male:
            male(c, x0 + 0.22, y - 0.28, 0.1)
        else:
            female(c, x0 + 0.22, y - 0.28, 0.11, "accent")


def swap(c, x, y):
    for dy, left, right in ((0.18, "accent", GREY), (-0.18, GREY, "accent")):
        block(c, x - 0.55, x, y + dy - 0.1, y + dy + 0.1, left)
        block(c, x, x + 0.55, y + dy - 0.1, y + dy + 0.1, right)


def wheel(c, x, y):
    n, r, big = 10, 0.27, 0.4
    pts = []
    for k in range(n):
        a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        pts += [(x + r * math.cos(a), y + r * math.sin(a)), (x + big * math.cos(b), y + big * math.sin(b))]
    c.polygon(pts, fill=GREY, color="ink", width=0.8)
    c.circle((x, y), 0.06, fill="white", color="ink", width=0.8)
    c.polyline([(x + 0.85, y + 0.42), (x + 0.33, y + 0.2)], color="accent", width=2.0)
    c.point((x + 0.85, y + 0.42), color="accent", r=2.0)


def shell(c, x, y):
    snail(c, x + 0.05, y - 0.38, 0.58)


def target(c, x, y):
    for r in (0.42, 0.28, 0.14):
        c.circle((x, y), r, color="ink", width=0.9, fill="white" if r != 0.14 else "accent")
    c.arrow((x + 0.55, y), (x + 1.15, y), color="accent", width=1.2)


def twigs(c, x, y):
    c.segment((x - 0.75, y), (x - 0.4, y), color=GREY, width=1.4)
    for d in (-1, 1):
        c.polyline([(x - 0.4, y), (x - 0.4, y + 0.24 * d), (x + 0.0, y + 0.24 * d)], color=GREY, width=1.4)
        for e in (-1, 1):
            z = y + 0.24 * d + 0.12 * e
            c.polyline([(x, y + 0.24 * d), (x, z), (x + 0.7, z)], color=GREY, width=1.4)
    for z in (0.36, -0.12):
        c.polyline([(x + 0.45, y + z), (x + 0.45, y + z + 0.1), (x + 0.7, y + z + 0.1)], color="accent", width=1.6)


UP, DOWN = 4.45, 1.45
STOPS = [
    (1.6, UP, striped, ["Lives without", "males"]),
    (4.65, UP, sons, ["The price", "of sons"]),
    (7.7, UP, swap, ["What mixing", "breaks and makes"]),
    (10.75, UP, wheel, ["The ratchet"]),
    (9.9, DOWN, shell, ["A snail with", "two ways"]),
    (6.35, DOWN, target, ["A moving", "target"]),
    (2.9, DOWN, twigs, ["Young twigs"]),
]


@figure("e1-10-chapter-map", size=(w(0.95), 5.9 / 2.54), aspect="equal",
        alt="A path with seven stops in two rows, each with a small icon. Upper row, left to right. Lives without "
            "males: a striped lizard. The price of sons: one dot that leads to two dots, beside one dot that "
            "leads to a dot and a square. What mixing breaks and makes: two bars that swap their halves. The "
            "ratchet: a toothed wheel with a catch. The path turns to the lower row, read from right to left. A "
            "snail with two ways: a spiral shell. A moving target: three rings with an arrow. Young twigs: a "
            "branching tree with short coloured twigs at its tips.")
def chapter_map(c):
    sheet(c, 12.75, 5.9)
    c.path([(0.2, UP), (11.75, UP)], color="muted", width=1.2)
    c.path([(11.75, UP), (12.5, UP - 0.75), (12.5, DOWN + 0.75), (11.75, DOWN)], color="muted", width=1.2)
    c.path([(11.75, DOWN), (0.6, DOWN)], color="muted", width=1.2, arrow="->")
    for x, y, icon, title in STOPS:
        c.point((x, y), color="ink", r=2.2)
        icon(c, x, y + 0.75)
        for k, line in enumerate(title):
            words(c, x, y - 0.38 - 0.42 * k, line)
