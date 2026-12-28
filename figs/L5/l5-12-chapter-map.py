"""L5, Chapter 12, fig:l5-12-chapter-map (index.md). The eight stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l5_12 import BLUE, CODE, FOREST, GREEN, WOOD, die, expected, frame, grass, lines, rosette, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def throw(c, x, y):
    die(c, x - 0.1, y - 0.08, 0.2, 5)
    die(c, x + 0.13, y + 0.1, 0.2, 2)


def square(c, x, y):
    frame(c, x - 0.17, y - 0.17, 0.34, width=1.4)
    rosette(c, x - 0.03, y + 0.02, 0.1)
    rosette(c, x + 0.17, y - 0.08, 0.1, turn=20)


def line(c, x, y):
    c.segment((x - 0.29, y + 0.12), (x + 0.29, y - 0.12), color="ink", width=1.1)
    for k in range(4):
        q = -0.22 + 0.147 * k
        frame(c, x + q - 0.045, y - 0.414 * q - 0.045, 0.09, width=1.0, fill="white")


def clumps(c, x, y):
    rng = np.random.default_rng(2)
    for a, b, n in ((-0.12, 0.1, 10), (0.13, -0.1, 14)):
        for p, q in rng.normal(0, 0.05, (n, 2)):
            c.circle((x + a + p, y + b + q), 0.018, color=None, fill="ink", n=8)


def clock(c, x, y):
    c.circle((x, y), 0.21, color="ink", width=0.9, fill=tint(BLUE, 0.85))
    for k in range(12):
        a = np.pi * k / 6
        c.segment((x + 0.17 * np.cos(a), y + 0.17 * np.sin(a)), (x + 0.2 * np.cos(a), y + 0.2 * np.sin(a)), color="ink", width=0.6)
    c.path([(x, y + 0.14), (x, y), (x + 0.09, y - 0.05)], color="accent", width=1.3)


def curve(c, x, y):
    c.path([(x - 0.23, y + 0.2), (x - 0.23, y - 0.17), (x + 0.25, y - 0.17)], color="ink", width=0.9)
    c.path([(x - 0.23 + 0.0094 * (k + 1), y - 0.17 + 0.0015 * s) for k, s in enumerate(FOREST)], color="accent", width=1.3)


def scales(c, x, y):
    tree(c, x + 0.08, y - 0.22, 0.45)
    grass(c, x - 0.16, y - 0.2, 0.13)


def wrong(c, x, y):
    frame(c, x - 0.16, y - 0.16, 0.32, color="ink", width=1.0, fill="white")
    c.segment((x - 0.1, y - 0.1), (x + 0.1, y + 0.1), color="accent", width=1.8)
    c.segment((x - 0.1, y + 0.1), (x + 0.1, y - 0.1), color="accent", width=1.8)


STOPS = [
    (0.65, 2.55, throw, ["Where do", "you throw?"]),
    (1.95, 2.55, square, ["How big is", "the square?"]),
    (3.25, 2.55, line, ["A line across", "a change"]),
    (4.5, 2.55, clumps, ["Plants", "in clumps"]),
    (0.75, 0.85, clock, ["An hour", "or a day"]),
    (2.0, 0.85, curve, ["The list", "still grows"]),
    (3.25, 0.85, scales, ["Across", "scales"]),
    (4.5, 0.85, wrong, ["Wrong", "ideas"]),
]


@figure("l5-12-chapter-map", size=(W, H), aspect="equal",
        alt="A path with eight stops, each with a small drawing. Where and how to look: 1, where do you throw; 2, how big"
            " is the square; 3, a line across a change; 4, plants in clumps. How long to look: 5, an hour or a day; 6, the"
            " list still grows; 7, across scales; 8, wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.15
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "where and how to look", color="mutedtext")
    c.text((2.65, 1.42), "how long to look", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
