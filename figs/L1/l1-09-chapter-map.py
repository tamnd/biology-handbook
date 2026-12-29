"""L1, Chapter 9, fig:l1-09-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _l1_09 import CODE, SEA, caterpillar, clock, grass, grasshopper, island, ladybird, leaf, lines, lizard, rect, spider, stump, thorn_twig, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.36


def bite(c, x, y):
    leaf(c, x - 0.27, y - 0.12, 0.58, 8, 1.2, bite=(0.52, 1, 0.20), width=0.6, stalk=0)
    caterpillar(c, [(x - 0.20, y + 0.13), (x - 0.02, y + 0.18), (x + 0.18, y + 0.14)], 0.085, stripes=5, width=0.6)


def islands(c, x, y):
    rect(c, x - 0.30, y - 0.20, x + 0.30, y - 0.12, fill=SEA, color=None)
    island(c, x, y - 0.12, 0.27, 0.09)
    lizard(c, x + 0.06, y - 0.03, 0.27, width=0.6)


def day(c, x, y):
    clock(c, x + 0.13, y + 0.06, 0.15)
    ladybird(c, x - 0.14, y - 0.08, 0.25, 60, width=0.6)


def alive(c, x, y):
    stump(c, x, y - 0.24, 0.48, 4, width=0.8)


def thorns(c, x, y):
    thorn_twig(c, x - 0.29, y - 0.05, 0.58, 10, width=0.8)


def watch(c, x, y):
    grass(c, x - 0.12, y - 0.27, 0.22, width=0.8)
    grasshopper(c, x + 0.03, y - 0.24, 0.28, width=0.6)
    spider(c, x, y + 0.15, 0.32, -90, width=0.6)


def scales(c, x, y):
    c.path([(x - 0.27, y - 0.02), (x + 0.28, y - 0.02)], color="ink", width=1.0, arrow="->")
    for k, u in enumerate((-0.20, -0.08, 0.05, 0.17)):
        c.segment((x + u, y - 0.07), (x + u, y + 0.03), color="ink", width=0.9)
        c.circle((x + u, y + 0.10), 0.018 + 0.011 * k, fill="accent", color=None, n=14)


STOPS = [
    (0.95, 2.62, bite, ["A bite", "and a kill"]),
    (2.65, 2.62, islands, ["Islands"]),
    (4.35, 2.62, day, ["One eater's", "day"]),
    (0.80, 0.90, alive, ["Eaten", "and alive"]),
    (2.02, 0.90, thorns, ["Thorns and", "bitter leaves"]),
    (3.24, 0.90, watch, ["On the", "watch"]),
    (4.55, 0.90, scales, ["Across", "scales"]),
]


@figure("l1-09-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a leaf with a bite and a caterpillar, a small island with a lizard, a ladybird beside a clock, a cut stem with new"
            " shoots, a twig with long thorns, a grasshopper under a spider, and a line of time. The headings are the eater, the eaten, and all together.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.28), "the eater", color="mutedtext")
    c.text((2.02, 1.45), "the eaten", color="mutedtext")
    c.text((4.50, 1.45), "all together", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
