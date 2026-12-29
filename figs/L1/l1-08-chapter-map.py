"""L1, Chapter 8, fig:l1-08-chapter-map (index.md). The six stops of the chapter in two rows. Our own drawing."""

import numpy as np

from _l1_08 import CODE, GREEN, ROCK, SEA, STRONG, WEAK, ant, barnacle, bird, from_above, lines, needle, oval, polar, rodent, spruce, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.95), 3.3
R = 0.42


def bands(c, x, y):
    c.polygon([(x - 0.30, y - 0.25), (x - 0.10, y + 0.28), (x + 0.30, y + 0.28), (x + 0.30, y - 0.25)], fill=ROCK, color="ink", width=0.7)
    for k, (u, v) in enumerate(((-0.17, -0.17), (0.0, -0.16), (0.18, -0.17), (-0.08, -0.03), (0.09, -0.03), (0.21, -0.03))):
        from_above(c, x + u, y + v, 0.075, STRONG, key=f"m{k}", width=0.5, plates=False)
    for k, u in enumerate((-0.04, 0.06, 0.15, 0.24)):
        from_above(c, x + u, y + (0.14 if k % 2 else 0.18), 0.042, WEAK, key=f"n{k}", width=0.5, plates=False)


def stone(c, x, y):
    c.polygon([(x - 0.33, y - 0.14), (x + 0.23, y - 0.14), (x + 0.33, y + 0.10), (x - 0.23, y + 0.10)], fill=ROCK, color="ink", width=0.7)
    c.polygon([(x - 0.33, y - 0.14), (x + 0.23, y - 0.14), (x + 0.23, y - 0.22), (x - 0.33, y - 0.22)], fill=tint("muted", 0.5), color="ink", width=0.7)
    c.segment((x, y - 0.02), (x, y + 0.20), color="ink", width=2.6)
    c.segment((x - 0.07, y + 0.21), (x + 0.07, y + 0.21), color="ink", width=2.6)
    barnacle(c, x - 0.17, y - 0.06, 0.17, STRONG, width=0.6)
    barnacle(c, x + 0.17, y - 0.06, 0.12, WEAK, width=0.6)


def flask(c, x, y):
    c.polygon([(x - 0.27, y - 0.24), (x + 0.27, y - 0.24), (x + 0.15, y + 0.03), (x - 0.15, y + 0.03)], fill=SEA, color=None)
    c.path([(x - 0.07, y + 0.32), (x - 0.07, y + 0.20), (x - 0.27, y - 0.24), (x + 0.27, y - 0.24), (x + 0.07, y + 0.20), (x + 0.07, y + 0.32)], color="ink", width=1.0)
    for u, v, a in ((-0.09, -0.13, 20), (0.09, -0.16, -35), (0.02, -0.05, 70)):
        needle(c, x + u, y + v, 0.18, a, width=0.4, fill=GREEN)


def one_left(c, x, y):
    c.circle((x - 0.10, y), 0.20, fill="ink", color=None)
    c.circle((x + 0.23, y), 0.065, fill="ink", color=None)
    for m in (-1, 1):
        c.segment((x + 0.14, y - 0.10 * m), (x + 0.32, y + 0.10 * m), color="accent", width=1.6)


def tree(c, x, y):
    spruce(c, x - 0.05, y - 0.34, 0.20, 0.56, [tint(GREEN, 0.4)] * 4, width=0.5, trunk=0.07)
    bird(c, x + 0.20, y - 0.02, 0.24, width=0.5)
    c.segment((x + 0.08, y - 0.02), (x + 0.32, y - 0.02), color="ink", width=0.9)


def eaters(c, x, y):
    rodent(c, x + 0.04, y + 0.05, 0.28, width=0.6)
    c.polygon(oval(x, y - 0.06, 0.05, 0.035), fill=tint("membrane", 0.2), color="ink", width=0.6)
    ant(c, x, y - 0.22, 0.34, width=0.6)


STOPS = [
    (0.80, 2.55, bands, ["Two bands", "on one rock"]),
    (2.51, 2.55, stone, ["The stones that", "Connell moved"]),
    (4.22, 2.55, flask, ["A cup of silica", "for two"]),
    (0.80, 0.86, one_left, ["When one", "takes all"]),
    (2.51, 0.86, tree, ["Five warblers", "in one spruce"]),
    (4.22, 0.86, eaters, ["How often", "competition bites"]),
]


@figure("l1-08-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six stops in two rows, each with a small drawing: a rock with two bands of barnacles, a stone with a screw, a flask with needles, a large dot beside a small one with"
            " a cross, a spruce with a bird, and a mouse and an ant with a seed.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.86, 1.52
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.14, 4.92, 0.10
    c.path([(0.12, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(4.96, low)], color="muted", width=1.1, arrow="->")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.12, [f"{k + 1}~~{title[0]}", *title[1:]])
