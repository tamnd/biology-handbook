"""A1, Chapter 1, fig:a1-01-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small
drawing."""

import numpy as np

from _a1_01 import CODE, GREEN, at, cell, collared, crust, ellipse, fork, hair, lines, packed, rod, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def stone(c, x, y):
    holes = crust(c, x, y - 0.17, 0.3, cones=((-0.35, 0.25), (0.25, 0.4)), wide=0.85)
    for hx, hy in holes:
        for k in range(5):
            c.circle((hx + 0.02 * np.sin(2 * k), hy + 0.035 + 0.04 * k), 0.012 + 0.002 * k, color=None, fill=tint("water", 0.3), n=8)


def cluster(c, x, y):
    for k, (px, py) in enumerate(packed(x, y, 0.23, 0.23, 0.14)):
        cell(c, px, py, 0.068, seed=k)


def food(c, x, y):
    cell(c, x - 0.05, y - 0.02, 0.19, seed=4)
    for dx, dy, a in ((0.21, 0.13, 30), (0.24, -0.02, 80), (0.17, -0.17, -30), (0.08, 0.24, 10)):
        rod(c, x + dx, y + dy, a, colour="water")


def swimmer(c, x, y):
    for k in range(16):
        a = 360 * k / 16
        hair(c, x + 0.18 * np.cos(np.radians(a)), y + 0.18 * np.sin(np.radians(a)), a, 0.09, amp=0.012, waves=1, width=0.6)
    c.circle((x, y), 0.2, color=None, fill="white")
    for k, (px, py) in enumerate(packed(x, y, 0.15, 0.15, 0.1)):
        cell(c, px, py, 0.05, seed=k, nucleus=False)


def branch(c, x, y):
    c.rounded_rect(x - 0.05, y - 0.02, x + 0.24, y + 0.24, 0.03, color=None, width=0, fill=tint("accent", 0.8))
    m = fork(c, x + 0.03, [y + 0.18, y + 0.04], x + 0.2, stem=x - 0.1, color="accent", width=1.4)
    m = fork(c, x - 0.1, [m, y - 0.1], [x - 0.1, x + 0.2], stem=x - 0.2)
    fork(c, x - 0.2, [m, y - 0.21], [x - 0.2, x + 0.2], stem=x - 0.27)


def collar(c, x, y):
    collared(c, x, y - 0.14, 0.24, tail=1.45)


def sizes(c, x, y):
    whale(c, x + 0.02, y - 0.05, 0.52)
    fly(c, x - 0.12, y + 0.19, 0.09)


def whale(c, x, y, s):
    body = [(0.5, 0.0), (0.42, 0.1), (0.2, 0.15), (-0.05, 0.12), (-0.3, 0.04), (-0.42, 0.03), (-0.52, 0.12), (-0.5, 0.0), (-0.54, -0.07), (-0.42, -0.02),
            (-0.25, -0.05), (0.05, -0.13), (0.3, -0.12), (0.46, -0.07)]
    c.spline(at(body, x, y, s), closed=True, fill=tint("water", 0.35), color=tint("ink", 0.2), width=0.7)
    c.point(tuple(at([(0.37, 0.01)], x, y, s)[0]), r=0.8, color="ink")


def fly(c, x, y, s):
    c.polygon(at(ellipse(0.42, 0.24, x=-0.3), x, y, s), fill="ink", color=None)
    c.polygon(at(ellipse(0.22, 0.2, x=0.25), x, y, s), fill="ink", color=None)
    for q in (-0.35, -0.1, 0.12):
        c.path(at([(q, 0), (q - 0.12, -0.55)], x, y, s), color="ink", width=0.5)
        c.path(at([(q, 0), (q - 0.12, 0.55)], x, y, s), color="ink", width=0.5)
    for q in (0.3, -0.3):
        c.path(at([(0.4, q / 3), (0.9, q)], x, y, s), color="ink", width=0.5)


STOPS = [
    (0.72, 2.55, stone, ["The stone", "that pumps"]),
    (2.0, 2.55, cluster, ["Cells", "hold together"]),
    (3.28, 2.55, food, ["Food", "from others"]),
    (4.5, 2.55, swimmer, ["A moving", "ball"]),
    (0.95, 0.85, branch, ["One", "branch"]),
    (2.65, 0.85, collar, ["Nearest", "relatives"]),
    (4.35, 0.85, sizes, ["Small", "and large"]),
]


@figure("a1-01-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. A sponge and four signs: the stone that pumps, cells hold together, food from"
            " others, a moving ball. What the name means: one branch, nearest relatives, small and large.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.55, 0.85, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((2.65, 3.25), "a sponge and four signs", color="mutedtext")
    c.text((2.65, 1.42), "what the name means", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
