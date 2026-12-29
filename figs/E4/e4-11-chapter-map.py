"""E4, Chapter 11, fig:e4-11-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_11 import BONE, CODE, COAL, MUD, PEAT, SAND, SKIN, club_moss, dimetrodon, dragon, egg, oval, put, say, skull, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
R = 0.42


def tree(c, x, y):
    club_moss(c, x, y - 0.33, 0.7, 0.055, share=0.7, depth=2, width=0.5, marks=False, leaf=0.05, grain=0.006)


def seam(c, x, y):
    edges = [-0.42, -0.2, -0.08, 0.08, 0.24, 0.42]
    for lo, hi, fill in zip(edges, edges[1:], (MUD, COAL, SAND, MUD, PEAT), strict=False):
        v = np.linspace(lo, hi, 9)
        half = np.sqrt(np.maximum(R ** 2 - v ** 2, 0)) * 0.985
        c.polygon(np.concatenate([np.stack([x - half, y + v], axis=1), np.stack([x + half, y + v], axis=1)[::-1]]), fill=fill, color=None)
        if lo > -0.4:
            c.segment((x - half[0], y + lo), (x + half[0], y + lo), color="ink", width=0.5)
    c.circle((x, y), R, fill=None, color="ink", width=1.0, n=60)


def ear(c, x, y):
    c.polygon(put(sh.union([sh.tube(np.array([(-0.24, -0.2), (-0.17, 0.02), (-0.1, 0.18)]), np.array([0.05, 0.07, 0.1])), oval(-0.1, 0.18, 0.08, 0.085)], grain=0.006), x, y), fill=SKIN, color="ink", width=0.8)
    c.polygon(put(sh.union([oval(0.055, 0.17, 0.085, 0.08), sh.tube(np.array([(0.07, 0.15), (0.1, 0.02), (0.1, -0.1)]), np.array([0.09, 0.055, 0.035]))], grain=0.006), x, y), fill=BONE, color="ink", width=0.8)
    for v in (-0.06, 0.05):
        c.spline(put([(0.12, -0.12), (0.18, -0.12 + v), (0.27, -0.12 + v)], x, y), color="muted", width=2.2)
    c.segment((x + 0.28, y - 0.22), (x + 0.28, y - 0.03), color="muted", width=3)


STOPS = [
    (0.8, 2.6, tree, ["Giant", "club mosses"]),
    (2.6, 2.6, seam, ["From peat", "to coal"]),
    (4.4, 2.6, lambda c, x, y: dragon(c, x, y + 0.06, 0.74, width=0.6, body=1.2, vein=0.25), ["Giants", "and air"]),
    (0.75, 0.88, lambda c, x, y: egg(c, x, y, 0.35, 0.25, width=0.7), ["The egg", "on land"]),
    (2.0, 0.88, lambda c, x, y: skull(c, x - 0.31, y - 0.13, 0.62, "one", width=0.6), ["Holes in", "the skull"]),
    (3.25, 0.88, lambda c, x, y: dimetrodon(c, x - 0.335, y - 0.18, 0.146, width=0.5, spines=15), ["The sail of", "Dimetrodon"]),
    (4.5, 0.88, ear, ["Jaw bones", "that hear"]),
]


@figure("e4-11-chapter-map", size=(W, H), aspect="equal",
        alt="Seven stops on a path in two rows, each with a small drawing. In the swamp: 1 the giant club mosses; 2 from peat to coal; 3 giants and air. Out of the swamp: 4 the egg; 5 holes in the"
            " skull; 6 the sail; 7 the ear.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.6, 0.88, 1.66
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.16, 0.13
    c.path([(0.15, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    say(c, 2.6, 3.32, "in the swamp", color="mutedtext")
    say(c, 2.6, 1.5, "out of the swamp", color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
