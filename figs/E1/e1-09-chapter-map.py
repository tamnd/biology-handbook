"""E1, Chapter 9, fig:e1-09-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import math

from _e1_09 import CODE, FAINT, WARM, animal, box, guppy, oval, sheet, w, widowbird, words  # noqa: F401
from bhb.figlib import figure, tint

R = 0.95
UP, LOW = 6.75, 2.35


def bird(c, x, y):
    widowbird(c, x + 0.22, y - 0.12, 0.029, 30)


def contest(c, x, y):
    for d in (-1, 1):
        c.circle((x + 0.3 * d, y + 0.25), 0.21, color="ink", fill=tint("ink", 0.25), width=0.8)
        c.polygon([(x + 0.08 * d, y + 0.33), (x + 0.0, y + 0.25), (x + 0.08 * d, y + 0.17)], fill="accent", color="accent", width=0.4)
    c.circle((x, y - 0.42), 0.21, color="ink", fill=FAINT, width=0.8)


def scales(c, x, y):
    c.segment((x, y - 0.6), (x, y + 0.45), color="ink", width=1.2)
    c.segment((x - 0.25, y - 0.6), (x + 0.25, y - 0.6), color="ink", width=1.2)
    a, b = (x - 0.58, y + 0.22), (x + 0.58, y + 0.62)
    c.segment(a, b, color="ink", width=1.2)
    for (px, py), n in ((a, 3), (b, 1)):
        c.path([(px - 0.24, py - 0.38), (px, py), (px + 0.24, py - 0.38)], color="ink", width=0.6)
        c.segment((px - 0.27, py - 0.38), (px + 0.27, py - 0.38), color="ink", width=1.2)
        for i in range(n):
            c.circle((px + 0.16 * (i - (n - 1) / 2), py - 0.3), 0.075, color=None, fill="accent")


def gift(c, x, y):
    box(c, x - 0.42, y - 0.45, x + 0.42, y + 0.2, fill=WARM)
    c.segment((x, y - 0.45), (x, y + 0.2), color="ink", width=1.2)
    c.segment((x - 0.42, y - 0.12), (x + 0.42, y - 0.12), color="ink", width=1.2)
    for d in (-1, 1):
        c.polygon(oval(x + 0.17 * d, y + 0.33, 0.19, 0.1, turn=28 * d), fill="white", color="ink", width=0.9)


def turning(c, x, y):
    for start in (20, 200):
        pts = [(x + 0.5 * math.cos(math.radians(start + 7 * i)), y + 0.5 * math.sin(math.radians(start + 7 * i))) for i in range(20)]
        c.path(pts, color="accent" if start == 20 else "ink", width=1.6, arrow="->")


def hunted(c, x, y):
    c.spline([(x - 0.12, y - 0.2), (x + 0.15, y + 0.1), (x + 0.5, y + 0.08), (x + 0.72, y - 0.18), (x + 0.45, y - 0.42), (x + 0.12, y - 0.42)],
             closed=True, fill=tint("ink", 0.55), color="ink", width=0.7)
    c.polygon([(x - 0.12, y - 0.2), (x + 0.1, y - 0.22), (x - 0.02, y - 0.36)], fill="white", color="ink", width=0.5)
    c.circle((x + 0.16, y - 0.08), 0.04, color=None, fill="white")
    guppy(c, x - 0.2, y + 0.33, 1.05, 8)


def two_birds(c, x, y):
    animal(c, x - 0.05, y + 0.22, False, 0.12, s=1.15)
    animal(c, x + 0.02, y - 0.42, True, 0.12, s=0.72)


STOPS = [(1.55, UP, bird, ("Cut the tail", "")), (4.95, UP, contest, ("Contest and", "choice")),
         (8.35, UP, scales, ("Who is in", "short supply")), (11.75, UP, gift, ("Gains and", "signals")),
         (10.9, LOW, turning, ("Trait and", "preference")), (6.65, LOW, hunted, ("Costs", "")),
         (2.4, LOW, two_birds, ("Roles turned", "round"))]


@figure("e1-09-chapter-map", size=(w(1), 8.7 / 2.54), aspect="equal",
        alt="A path with seven stops, four in the upper row from left to right and three in the lower row from right to left:"
            " a bird with a long tail; two dark dots that face each other above a pale one; a balance with one side down; a small"
            " packet; two arrows that turn round each other; a spotted fish with a larger fish behind it; a large bird and a small"
            " one.")
def chapter_map(c):
    sheet(c, 13.4, 8.7)
    turn = [math.radians(9 * i) for i in range(11)]
    c.path([(0.3, UP), (12.7, UP)] + [(12.7 + 0.45 * math.sin(t), UP - 0.45 + 0.45 * math.cos(t)) for t in turn]
           + [(12.7 + 0.45 * math.cos(t), LOW + 0.45 - 0.45 * math.sin(t)) for t in turn] + [(0.4, LOW)], color="muted", width=1.3,
           arrow="->")
    for i, (x, y, icon, name) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", fill="white", width=1.0)
        icon(c, x, y)
        words(c, x, y - R - 0.35, f"{i + 1}~~{name[0]}")
        if name[1]:
            words(c, x, y - R - 0.8, name[1])
