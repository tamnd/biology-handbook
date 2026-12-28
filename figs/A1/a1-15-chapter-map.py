"""A1, Chapter 15, fig:a1-15-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _a1_15 import CODE, GUEST, SHELL, boxes, clam, crab_below, greenworm, heron, hornsnail, killifish, lines, mark_tree, sun, trochophore, veliger, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.36


def green(c, x, y):
    greenworm(c, x, y - 0.10, 0.54, dots=40, wide=0.28, r=0.022, width=0.7)
    sun(c, x, y + 0.14, 0.055)


def crab(c, x, y):
    crab_below(c, x, y - 0.03, 0.36, width=0.6)


def hosts(c, x, y):
    hornsnail(c, x - 0.10, y - 0.24, 0.23, width=0.6)
    killifish(c, x + 0.15, y - 0.06, 0.26, cysts=False, width=0.6, eye=False)
    heron(c, x - 0.05, y + 0.15, 0.32, width=0.6)


def colony(c, x, y):
    boxes(c, x, y - 0.27, 3, 0.10, 0.145, up={(-1, 2), (1, 1)}, reach=0.12, width=0.6)


def lives(c, x, y):
    veliger(c, x, y + 0.06, 0.24, width=0.6)
    c.segment((x - 0.20, y + 0.24), (x + 0.20, y + 0.24), color="water", width=1.4)
    clam(c, x, y - 0.24, 0.15, siphon=0.07, width=0.6)


def same(c, x, y):
    trochophore(c, x, y - 0.03, 0.42, gut=False, belts=2, width=0.7, hair=0.6)


STOPS = [
    (0.95, 2.62, green, ["A worm", "on light"]),
    (2.65, 2.62, crab, ["A barnacle", "in a crab"]),
    (4.35, 2.62, hosts, ["Three", "hosts"]),
    (0.80, 0.90, colony, ["One or", "many?"]),
    (2.02, 0.90, lives, ["Two lives"]),
    (3.24, 0.90, same, ["The same", "swimmer"]),
    (4.55, 0.90, mark_tree, ["The tree"]),
]


@figure("a1-15-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a green worm under a sun, a crab with a sac, a snail with a fish and a bird, a twig of boxes, a small larva above"
            " a clam, a larva with belts of hairs, and a small tree with marks at its tips.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.28), "in or on another", color="mutedtext")
    c.text((2.02, 1.45), "what is one animal", color="mutedtext")
    c.text((4.50, 1.45), "all together", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
