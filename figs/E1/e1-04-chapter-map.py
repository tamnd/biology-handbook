"""E1, Chapter 4, fig:e1-04-chapter-map (index.md). The path of the chapter: seven stops in two rows, each with an icon
that the chapter draws again later."""

import math

from _e1_04 import CODE, GREY, bar, cell, dish, sheet, w, words  # noqa: F401
from bhb.figlib import figure


def question(c, x, y):
    c.rounded_rect(x - 0.62, y - 0.32, x + 0.62, y + 0.32, 0.3, color="ink", width=1.0)
    c.text((x, y), "?", pos="center", size="small", color="accent")


def two_sets(c, x, y):
    for i, v in enumerate((0.42, 0.46, 0.4)):
        bar(c, x - 0.75 + 0.22 * i, y - 0.4, y - 0.4 + v, 0.15)
    for i, v in enumerate((0.06, 0.85, 0.12)):
        bar(c, x + 0.3 + 0.22 * i, y - 0.4, y - 0.4 + v, 0.15, fill="accent")


def full_and_empty(c, x, y):
    dish(c, x - 0.47, y, 0.4)
    dish(c, x + 0.47, y, 0.4)
    for r, n in ((0, 1), (0.13, 6), (0.27, 12)):
        for i in range(n):
            a = 2 * math.pi * i / n + r
            c.point((x - 0.47 + r * math.cos(a), y + r * math.sin(a)), color="accent", r=0.8)


def falling(c, x, y):
    c.segment((x - 0.6, y - 0.4), (x - 0.6, y + 0.45), color="ink", width=0.9)
    c.segment((x - 0.6, y - 0.4), (x + 0.65, y - 0.4), color="ink", width=0.9)
    c.polyline([(x - 0.6 + 1.2 * t / 30, y - 0.4 + 0.8 * math.exp(-t / 9)) for t in range(31)], color="accent",
               width=1.4)


def stamp(c, x, y):
    c.segment((x, y + 0.24), (x, y + 0.45), color="ink", width=2.2)
    c.rounded_rect(x - 0.45, y + 0.08, x + 0.45, y + 0.26, 0.05, color="ink", width=0.9, fill=GREY)
    for i in range(7):
        c.segment((x - 0.39 + 0.13 * i, y + 0.08), (x - 0.39 + 0.13 * i, y), color="accent", width=0.8)
    c.polyline([(x - 0.55, y - 0.2), (x - 0.55, y - 0.38), (x + 0.55, y - 0.38), (x + 0.55, y - 0.2)], color="ink",
               width=1.0)


def die(c, x, y):
    c.rounded_rect(x - 0.38, y - 0.38, x + 0.38, y + 0.38, 0.08, color="ink", width=1.0)
    for dx, dy in ((-0.2, -0.2), (0.2, 0.2), (0, 0), (-0.2, 0.2), (0.2, -0.2)):
        c.point((x + dx, y + dy), color="accent", r=1.6)


def mixtures(c, x, y):
    for dy, left, right in ((0.18, "accent", GREY), (-0.18, GREY, "accent")):
        c.polygon([(x - 0.3, y + dy - 0.09), (x + 0.2, y + dy - 0.09), (x + 0.2, y + dy + 0.09),
                   (x - 0.3, y + dy + 0.09)], fill=left, color="ink", width=0.6)
        c.polygon([(x + 0.2, y + dy - 0.09), (x + 0.7, y + dy - 0.09), (x + 0.7, y + dy + 0.09),
                   (x + 0.2, y + dy + 0.09)], fill=right, color="ink", width=0.6)
    c.arrow((x - 1.0, y), (x - 0.42, y), color="ink", width=1.0)


UP, DOWN = 4.45, 1.45
STOPS = [
    (1.7, UP, question, ["Does need cause", "the change?"]),
    (4.95, UP, two_sets, ["Two", "predictions"]),
    (8.2, UP, full_and_empty, ["The counts", "of 1943"]),
    (11.45, UP, falling, ["Cultures", "with none"]),
    (10.0, DOWN, stamp, ["The velvet", "copy"]),
    (6.6, DOWN, die, ["What random", "means"]),
    (3.0, DOWN, mixtures, ["New mixtures and", "new arrivals"]),
]


@figure("e1-04-chapter-map", size=(w(1), 5.9 / 2.54), aspect="equal",
        alt="A path with seven stops in two rows, each with a small icon. Upper row, left to right. Does need cause"
            " the change: a cell with a question mark. Two predictions: two sets of bars, one even and one uneven. The"
            " counts of 1943: a dish full of dots beside an empty dish. Cultures with none: a falling curve. The path"
            " turns to the lower row, read from right to left. The velvet copy: a round stamp above a dish. What"
            " random means: a die. New mixtures and new arrivals: two half-coloured bars and an arrow from outside.")
def chapter_map(c):
    sheet(c, 13.4, 5.9)
    c.path([(0.2, UP), (12.4, UP)], color="muted", width=1.2)
    c.path([(12.4, UP), (13.15, UP - 0.75), (13.15, DOWN + 0.75), (12.4, DOWN)], color="muted", width=1.2)
    c.path([(12.4, DOWN), (0.6, DOWN)], color="muted", width=1.2, arrow="->")
    for x, y, icon, title in STOPS:
        c.point((x, y), color="ink", r=2.2)
        icon(c, x, y + 0.75)
        for k, line in enumerate(title):
            words(c, x, y - 0.38 - 0.42 * k, line)
