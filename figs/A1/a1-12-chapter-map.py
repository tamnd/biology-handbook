"""A1, Chapter 12, fig:a1-12-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _a1_12 import CLEAR, CODE, SKIN, acorn_worm, foot, larva, lines, oval, starfish, urchin, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def turning(c, x, y):
    starfish(c, x, y - 0.02, 0.29, turn=106, width=0.7)


def one_foot(c, x, y):
    c.segment((x - 0.2, y - 0.23), (x + 0.2, y - 0.23), color="muted", width=1.6)
    foot(c, (x, y - 0.03), (x, y - 0.21), (0.085, 0.085), wide=0.1, disc=0.1, fill=tint("accent", 0.6))


def two_to_five(c, x, y):
    larva(c, x + 0.04, y, 0.29, arm=0.3, band=False, gut=False)
    starfish(c, x - 0.045, y - 0.07, 0.12, fill="accent", grooves=False, mouth=False, width=0.4)


def ball(c, x, y):
    urchin(c, x, y - 0.01, 0.2, spines=20, mouth=False)


def halves(c, x, y):
    for m in (-1, 1):
        c.polygon(oval(x + 0.145 * m, y, 0.105, 0.12), fill="accent" if m < 0 else CLEAR, color="ink", width=0.8)


def worm(c, x, y):
    acorn_worm(c, x, y, 0.56, width=0.7)


def tree(c, x, y):
    c.path([(x + 0.2, y + 0.18), (x - 0.02, y + 0.18), (x - 0.02, y), (x + 0.2, y)], color="ink", width=1.0)
    c.path([(x - 0.02, y + 0.09), (x - 0.16, y + 0.09), (x - 0.16, y - 0.18), (x + 0.2, y - 0.18)], color="ink", width=1.0, dash="densely dashed")
    c.text((x - 0.23, y - 0.05), "?", color="accent")


STOPS = [
    (0.95, 2.62, turning, ["Turning", "over"]),
    (2.65, 2.62, one_foot, ["The feet"]),
    (0.75, 0.9, two_to_five, ["Two sides", "to five"]),
    (1.8, 0.9, ball, ["Five", "shapes"]),
    (2.8, 0.9, halves, ["Half an", "embryo"]),
    (3.8, 0.9, worm, ["Acorn", "worms"]),
    (4.72, 0.9, tree, ["The tree"]),
]


@figure("a1-12-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a starfish, a tube foot, a larva with a small star, a sea urchin, two cells that lie apart, an"
            " acorn worm, and a small tree with a question mark.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)], color="muted", width=1.1, arrow="->")
    c.text((1.8, 3.28), "the grown star", color="mutedtext")
    c.text((1.8, 1.45), "how it grows, and into what", color="mutedtext")
    c.text((4.26, 1.45), "relatives", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
