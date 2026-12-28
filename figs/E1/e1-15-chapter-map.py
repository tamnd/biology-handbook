"""E1, Chapter 15, fig:e1-15-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _e1_15 import BELLY, CODE, cut_fig, egg, half_tree, layers, lines, newt, orchid, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def pair(c, x, y):
    newt(c, x + 0.03, y - 0.2, 0.29, detail=False)


def dots(c, x, y):
    c.path([(x - 0.2, y + 0.2), (x - 0.2, y - 0.2), (x + 0.2, y - 0.2)], color="ink", width=0.8)
    c.segment((x - 0.18, y - 0.18), (x + 0.17, y + 0.17), color="muted", width=0.8, dash="dashed")
    for dx, dy in ((-0.1, -0.08), (-0.02, -0.04), (0.07, 0.04), (0.13, 0.13)):
        c.point((x + dx, y + dy), r=1.8, color="ink")
    c.point((x - 0.06, y + 0.17), r=2.4, color="accent")


def eggs(c, x, y):
    for k, (dx, dy, a) in enumerate(((-0.14, 0.08, 15), (-0.13, -0.12, -10), (0.03, 0.18, 5))):
        egg(c, x + dx, y + dy, 0.17, angle=a, fill=tint("water", 0.6), seed=k)
    egg(c, x + 0.1, y - 0.05, 0.27, angle=-20, spots=10, fill=tint(BELLY, 0.7))


def fig(c, x, y):
    cut_fig(c, x, y - 0.01, 0.29, heads="olsolsolsolsolsol")


def spur(c, x, y):
    orchid(c, x, y + 0.13, 0.15, 0.42, width=0.03)


def trees(c, x, y):
    a = half_tree(c, x - 0.07, y + 0.17, 0.17, 0.34, [(0, 1, 0.3), (2, 3, 0.45), (4, 5, 0.75)])
    b = half_tree(c, x + 0.07, y + 0.17, 0.17, 0.34, [(0, 1, 0.3), (2, 3, 0.45), (4, 5, 0.75)], mirror=True)
    for k in range(4):
        c.segment(a[k], b[k], color="accent", width=0.9)


def mud(c, x, y):
    layers(c, x - 0.15, y - 0.22, x + 0.15, y + 0.22, dark=2)


STOPS = [
    (0.95, 2.62, pair, ["Newts", "and snakes"]),
    (2.65, 2.62, dots, ["The test"]),
    (0.75, 0.9, eggs, ["Hosts and", "parasites"]),
    (1.8, 0.9, fig, ["Figs", "and wasps"]),
    (2.75, 0.9, spur, ["Long", "tongues"]),
    (3.7, 0.9, trees, ["Two", "trees"]),
    (4.62, 0.9, mud, ["A moving", "target"]),
]


@figure("e1-15-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. One pair and its test: newts and snakes, the test. Enemies and partners:"
            " hosts and parasites, figs and wasps, long tongues. Long and short times: two trees, a moving target.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((1.8, 3.28), "one pair and its test", color="mutedtext")
    c.text((1.75, 1.45), "enemies and partners", color="mutedtext")
    c.text((4.16, 1.45), "long and short times", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
