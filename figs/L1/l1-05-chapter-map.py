"""L1, Chapter 5, fig:l1-05-chapter-map. The path of the chapter in six stops. Not to scale."""

import math

from _l1_05 import CODE, WATER, bat, bend, cress, guppy, mouse, nest, oval, salmon, say, w  # noqa: F401
from bhb.figlib import figure, tint


def one_line(c, x, y):
    """A life as a line with a birth, three broods and an end."""
    c.segment((x - 0.95, y), (x + 0.95, y), color="ink", width=1.2)
    c.circle((x - 0.95, y), 0.09, fill="white", color="ink", width=0.9)
    c.segment((x + 0.95, y - 0.14), (x + 0.95, y + 0.14), color="ink", width=1.2)
    for q in (-0.15, 0.2, 0.55):
        c.segment((x + q, y), (x + q, y + 0.24), color="ink", width=0.9)
        for k in (-1, 0, 1):
            c.circle((x + q + 0.09 * k, y + 0.33), 0.055, fill="accent", color="ink", width=0.4)


def egg(c, x, y):
    nest(c, x, y - 0.02, s=0.72, eggs=3, extra=1)


def sizes(c, x, y):
    """Many small and few large young."""
    for r in range(3):
        for k in range(4):
            c.circle((x - 0.95 + 0.2 * k, y + 0.26 - 0.2 * r), 0.065, fill="accent", color="ink", width=0.5)
    c.segment((x, y - 0.3), (x, y + 0.4), color="muted", width=0.8)
    for k in (0, 1):
        c.circle((x + 0.35 + 0.46 * k, y + 0.05), 0.19, fill="accent", color="ink", width=0.7)


def fish(c, x, y):
    salmon(c, x, y + 0.08, s=0.62, fill=tint("accent", 0.7))


def fall(c, x, y):
    """A waterfall with a guppy above and one below."""
    c.polygon([(x - 1.0, y + 0.42), (x - 0.1, y + 0.42), (x - 0.02, y - 0.2), (x + 1.0, y - 0.2), (x + 1.0, y - 0.42),
               (x - 1.0, y - 0.42)], fill=tint("ink", 0.7), color="ink", width=0.8)
    c.polygon([(x - 1.0, y + 0.42), (x - 0.1, y + 0.42), (x - 0.1, y + 0.86), (x - 1.0, y + 0.86)], fill=WATER, color=None)
    c.polygon([(x + 0.1, y - 0.2), (x + 1.0, y - 0.2), (x + 1.0, y + 0.24), (x + 0.1, y + 0.24)], fill=WATER, color=None)
    c.segment((x - 1.0, y + 0.86), (x - 0.12, y + 0.86), color="water", width=0.9)
    c.segment((x + 0.2, y + 0.24), (x + 1.0, y + 0.24), color="water", width=0.9)
    for q in (0.0, 0.07, 0.14):
        c.path(bend((x - 0.14, y + 0.86 - q * 2), (x + 0.12 + q, y + 0.8 - q), (x + 0.1 + q, y - 0.18)), color="water", width=0.9)
    guppy(c, x - 0.6, y + 0.64, s=0.24, width=0.6)
    guppy(c, x + 0.66, y + 0.02, s=0.24, width=0.6)


def two_lives(c, x, y):
    mouse(c, x - 0.45, y - 0.1, s=0.44)
    bat(c, x + 0.55, y + 0.22, s=0.42, width=0.6)


TOP = [(1.5, one_line, ["A life on", "one line"]), (5.0, egg, ["The price of", "one more egg"]),
       (8.5, sizes, ["Few large or", "many small"])]
LOW = [(1.5, fish, ["Once or", "many times"]), (5.0, fall, ["Guppies above", "the waterfall"]),
       (8.5, two_lives, ["Fast lives and", "slow lives"])]


@figure("l1-05-chapter-map", size=(w(0.95), 3.15), aspect="equal",
        alt="A path with six stops in two rows: a line with three groups of dots, a life on one line; a nest with"
            " one coloured egg, the price of one more egg; twelve small balls beside two large ones, few large or"
            " many small; a salmon, once or many times; a small fish above a waterfall and one below, guppies"
            " above the waterfall; a mouse and a bat, fast lives and slow lives.")
def chapter_map(c):
    for y, stops in ((3.05, TOP), (0, LOW)):
        c.path([(0.1, y), (10.0, y)], color="muted", width=1.2, arrow="->")
        for x, icon, title in stops:
            c.point((x, y), color="ink", r=2.2)
            icon(c, x, y + 0.78)
            for k, line in enumerate(title):
                say(c, x, y - 0.32 - 0.38 * k, line)
