"""L1, Chapter 10, fig:l1-10-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l1_10 import CODE, ant, bee, buffalo, coral, curled_worm, egret, forest_tree, grass, grouse, lines, roots, thorn_twig, threads, tit, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
R = 0.36


def one(c, x, y):
    buffalo(c, x - 0.05, y - 0.16, 0.46, width=0.6)
    egret(c, x + 0.19, y - 0.16, 0.16, width=0.5)


def two(c, x, y):
    tit(c, x, y + 0.01, 0.55, ticks=6, width=0.6)


def three(c, x, y):
    grouse(c, x - 0.06, y - 0.16, 0.44, width=0.6, window=False)
    curled_worm(c, x + 0.17, y - 0.10, 0.08, width=1.2)


def four(c, x, y):
    forest_tree(c, x - 0.08, y - 0.26, 0.50, width=0.6)
    bee(c, x + 0.20, y + 0.02, 0.20, width=0.5)


def five(c, x, y):
    coral(c, x, y - 0.25, 0.46, edge=0.6)


def six(c, x, y):
    grass(c, x, y + 0.02, 0.26, width=0.7)
    c.segment((x - 0.26, y + 0.02), (x + 0.26, y + 0.02), color="ink", width=0.6)
    threads(c, x, y + 0.02, 0.27, reach=0.45, width=0.5)
    roots(c, x, y + 0.02, 0.27, width=1.0)


def seven(c, x, y):
    thorn_twig(c, x, y - 0.10, 0.62, bulbs=1, drops=0, width=0.6, places=3)
    ant(c, x + 0.10, y - 0.045, 0.17, width=0.5)


STOPS = [
    (0.85, 2.66, one, ["The company", "of a buffalo"]),
    (2.60, 2.66, two, ["Few birds,", "many ticks"]),
    (4.35, 2.66, three, ["The grouse", "and the worm"]),
    (0.78, 0.92, four, ["Coffee beside", "a forest"]),
    (2.02, 0.92, five, ["A coral and", "its algae"]),
    (3.26, 0.92, six, ["A fungus on", "the root"]),
    (4.55, 0.92, seven, ["When help", "turns to harm"]),
]


@figure("l1-10-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a buffalo with a bird, a small bird with dots, a grouse and a curled worm, a tree and a bee, a branched coral, a plant with"
            " threads on its roots, and a twig with thorns and an ant. Stops 1 and 2: who and how many. Stops 3 to 6: four pairs. Stop 7: the sign can turn.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.66, 0.92, 1.76
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.18, 0.12
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.26, low)], color="muted", width=1.1, arrow="->")
    c.text((1.72, 3.32), "who and how many", color="mutedtext")
    c.text((4.35, 3.32), "four pairs", color="mutedtext")
    c.text((2.02, 1.50), "four pairs", color="mutedtext")
    c.text((4.45, 1.50), "the sign can turn", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
