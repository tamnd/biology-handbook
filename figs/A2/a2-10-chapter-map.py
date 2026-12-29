"""A2, Chapter 10, fig:a2-10-chapter-map (index.md). Eight sections in four groups."""

import numpy as np

from _a2_10 import BRIGHT, DARK, MEAT, PLAIN, ROOMS, WALL, closed, disc, head, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58


def cup(c, x, y):
    """A small cup, a drop, and a bucket."""
    c.polygon([(x - 0.42, y + 0.10), (x - 0.18, y + 0.10), (x - 0.22, y - 0.07), (x - 0.38, y - 0.07)], fill=DARK, color="ink", width=0.9)
    c.arrow((x - 0.12, y + 0.06), (x + 0.08, y + 0.06), color="ink", width=1.4)
    c.polygon([(x + 0.12, y + 0.17), (x + 0.54, y + 0.17), (x + 0.47, y - 0.17), (x + 0.19, y - 0.17)], fill="white", color="ink", width=0.9)
    c.polygon([(x + 0.135, y + 0.09), (x + 0.525, y + 0.09), (x + 0.47, y - 0.17), (x + 0.19, y - 0.17)], fill=DARK, color="ink", width=0.9)


def rooms(c, x, y):
    s = 0.27
    at = np.array([x, y - 0.75 * s])
    c.polygon(closed(PLAIN) * s + at, fill=MEAT, color="ink", width=0.9)
    for q, f in zip(ROOMS, (DARK, BRIGHT, DARK, BRIGHT), strict=True):
        c.polygon(closed(q) * s + at, fill=f, color="ink", width=0.5)


def beat(c, x, y):
    line(c, (x - 0.50, y - 0.13), (x - 0.22, y - 0.12), (x - 0.14, y - 0.06), (x - 0.04, y + 0.16), (x + 0.08, y + 0.14), (x + 0.16, y - 0.09), (x + 0.26, y - 0.14), (x + 0.50, y - 0.13), color="series5", width=1.9)


def trace(c, x, y):
    c.path([(x - 0.52, y - 0.05), (x - 0.34, y - 0.05), (x - 0.27, y + 0.01), (x - 0.20, y - 0.05), (x - 0.10, y - 0.05), (x - 0.06, y - 0.09), (x, y + 0.18), (x + 0.06, y - 0.15), (x + 0.10, y - 0.05), (x + 0.24, y - 0.05), (x + 0.32, y + 0.04),
            (x + 0.40, y - 0.05), (x + 0.52, y - 0.05)], color="series2", width=1.7)


def tree(c, x, y):
    """One wide tube that parts into many thin ones and comes together again."""
    for v in (-0.15, -0.09, -0.03, 0.03, 0.09, 0.15):
        c.spline([(x - 0.30, y + 0.1 * v), (x - 0.14, y + v), (x + 0.14, y + v), (x + 0.30, y + 0.1 * v)], color=tint("energy", 0.30), width=1.3)
    c.segment((x - 0.56, y), (x - 0.28, y), color=BRIGHT, width=7)
    c.segment((x + 0.28, y), (x + 0.56, y), color=DARK, width=7)


def wall(c, x, y):
    c.segment((x - 0.52, y - 0.04), (x - 0.05, y - 0.04), color=WALL, width=6)
    c.segment((x + 0.05, y - 0.04), (x + 0.52, y - 0.04), color=WALL, width=6)
    c.arrow((x, y + 0.19), (x, y - 0.17), color="water", width=1.7)
    for u in (-0.30, 0.30):
        disc(c, x + u, y + 0.10, 0.075)


def stairs(c, x, y):
    p = [(x - 0.48, y - 0.17)]
    for k in range(5):
        p += [(x - 0.48 + 0.18 * k, y - 0.17 + 0.07 * k), (x - 0.30 + 0.18 * k, y - 0.17 + 0.07 * k)]
    c.polygon([*p, (p[-1][0], y - 0.17)], fill=tint("muted", 0.82), color="ink", width=0.9)
    c.arrow((x - 0.44, y - 0.01), (x + 0.10, y + 0.20), color="series5", width=1.7)


def many(c, x, y):
    for k, (u, v) in enumerate(((-0.46, -0.12), (-0.36, -0.02), (-0.27, -0.13), (-0.16, 0.02), (-0.07, -0.08), (0.03, 0.08), (0.12, -0.04), (0.22, 0.14), (0.31, 0.00), (0.42, 0.17), (0.48, 0.05))):
        c.circle((x + u, y + v), 0.028, fill="series1" if k % 2 else "series2", color=None)
    c.segment((x - 0.50, y - 0.12), (x + 0.50, y + 0.12), color="ink", width=1.4)


@figure("a2-10-chapter-map", size=(W, H), aspect="equal",
        alt="A map with eight numbered boxes in four groups. The count: 1 Harvey's sum. The heart: 2 rooms and valves, 3 one beat, 4 the spark. The vessels: 5 pressure "
            "and speed, 6 the thin wall. People: 7 on the stairs, 8 a country. Arrows lead from the count to the heart, from the heart to the vessels, and from the "
            "vessels to people.")
def chapter_map(c):
    c.view(0, W, 0, H)
    rows = [("The count", [("1  Harvey's sum", cup)]), ("The heart", [("2  rooms and valves", rooms), ("3  one beat", beat), ("4  the spark", trace)]),
            ("The vessels", [("5  pressure and speed", tree), ("6  the thin wall", wall)]), ("People", [("7  on the stairs", stairs), ("8  a country", many)])]
    for i, (name, boxes) in enumerate(rows):
        y = 3.16 - 0.91 * i
        head(c, 0.02, y, name, pos="right")
        for k, (words, icon) in enumerate(boxes):
            x0 = 0.94 + 1.46 * k
            c.rounded_rect(x0, y - 0.38, x0 + 1.40, y + 0.38, 0.08, color="muted", width=0.8, fill="white")
            icon(c, x0 + 0.70, y + 0.13)
            say(c, x0 + 0.70, y - 0.25, words)
        if i < 3:
            c.arrow((0.40, y - 0.20), (0.40, y - 0.70), color="ink", width=1.5)
