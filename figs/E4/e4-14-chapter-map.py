"""E4, Chapter 14, fig:e4-14-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_14 import CLAY, NEW, OLD, box, column_dots, crater_rings, dark_sun, fern, line, say, steps, w
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.36


def clay(c, x, y):
    box(c, x - 0.24, y - 0.2, x + 0.24, y - 0.02, OLD, width=0.6)
    box(c, x - 0.24, y + 0.03, x + 0.24, y + 0.2, NEW, width=0.6)
    box(c, x - 0.24, y - 0.02, x + 0.24, y + 0.03, CLAY, width=0.4)


def clock(c, x, y):
    c.circle((x, y), 0.24, fill="white", color="ink", width=1.4, n=60)
    for a in range(0, 360, 30):
        t = np.radians(a)
        line(c, (x + 0.2 * np.cos(t), y + 0.2 * np.sin(t)), (x + 0.23 * np.cos(t), y + 0.23 * np.sin(t)), width=0.8)
    line(c, (x, y), (x, y + 0.16), color="accent", width=1.6)
    line(c, (x, y), (x + 0.1, y + 0.05), width=1.6)


def last(c, x, y):
    line(c, (x - 0.25, y + 0.18), (x + 0.25, y + 0.18), width=1.2)
    for dx, d in ((-0.17, (0.03, 0.1, 0.16, 0.24, 0.31, 0.38)), (0.0, (0.12, 0.24, 0.36)), (0.17, (0.25, 0.4))):
        column_dots(c, x + dx, y + 0.18, d, r=1.4)


STOPS = [
    (0.8, 2.62, clay, ["A thin", "clay"]),
    (2.55, 2.62, lambda c, x, y: crater_rings(c, x, y, 0.24), ["The search", "for a crater"]),
    (4.3, 2.62, clock, ["The first", "day"]),
    (0.75, 0.9, lambda c, x, y: dark_sun(c, x, y + 0.03, 0.62), ["Dark", "years"]),
    (1.95, 0.9, lambda c, x, y: steps(c, x, y - 0.15, 0.54), ["Lavas", "in India"]),
    (3.25, 0.9, last, ["The last", "finds"]),
    (4.45, 0.9, lambda c, x, y: fern(c, x - 0.05, y - 0.27, 0.52), ["Who came", "through"]),
]


@figure("e4-14-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a dark band between two beds, two rings, a clock, a sun behind a cloud, a hill with flat steps, three "
            "dotted columns below a level line, and a fern leaf.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    for x, y, t in ((2.55, 3.28, "what happened"), (1.35, 1.5, "what killed"), (3.85, 1.5, "what the fossils say")):
        say(c, x, y, t, color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
