"""A1, Chapter 5, fig:a1-05-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _a1_05 import CLEAR, CLEARER, CODE, at, bell, capsule, coral, curve, ellipse, hydra, lines, polyp, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.36


def cut(c, x, y):
    t = np.linspace(0, np.pi, 30)
    dome = np.stack([0.28 * np.cos(t), 0.24 * np.sin(t)], axis=1)
    hole = np.stack([0.2 * np.cos(t[::-1]), 0.1 * np.sin(t[::-1])], axis=1)
    c.polygon(np.vstack([dome, hole]) + (x, y - 0.1), fill=CLEAR, color="ink", width=1.1)
    c.polygon(np.array([(-0.07, 0.06), (0.07, 0.06), (0.045, -0.15), (-0.045, -0.15)]) + (x, y - 0.07), fill=tint("accent", 0.55), color="ink", width=0.7)


def two(c, x, y):
    polyp(c, x - 0.17, y - 0.2, 0.26, arms=5)
    bell(c, x + 0.13, y - 0.02, 0.16, threads=7, arms=False, long=0.8)


def shot(c, x, y):
    c.path(curve((x, y - 0.05), (x + 0.02, y + 0.1), (x - 0.05, y + 0.19), (x + 0.06, y + 0.29)), color="accent", width=1.4)
    capsule(c, x, y - 0.1, 0.19, lid=False, points=False)


def net(c, x, y):
    c.circle((x, y), 0.26, color="ink", width=0.9, fill=CLEARER)
    web(c, x, y, 0.26)


def web(c, x, y, r, color="accent", width=0.7):
    """A web of short lines in a disc: nerve cells in no order."""
    rs = np.random.RandomState(4)
    p = [(0.0, 0.0)] + [(q * np.cos(a), q * np.sin(a)) for q, n, d in ((0.42, 5, 0.3), (0.82, 9, 0.0))
                        for a in d + np.arange(n) * 2 * np.pi / n + rs.uniform(-0.16, 0.16, n)]
    p = np.array(p) * r + (x, y)
    for i in range(len(p)):
        for j in range(i):
            if np.hypot(*(p[i] - p[j])) < 0.66 * r:
                c.segment(p[i], p[j], color=color, width=width)
    for q in p:
        c.circle(q, 0.055 * r, color=None, fill=color, n=12)


def tree(c, x, y):
    ys = [0.2, 0.07, -0.06, -0.19]
    fork = [(-0.14, 0.09), (0.0, -0.01), (0.12, -0.125)]
    c.segment((x - 0.26, y + 0.09), (x - 0.14, y + 0.09), color="ink", width=1.1)
    for k, (u, v) in enumerate(fork):
        nxt = fork[k + 1] if k < 2 else (0.24, ys[3])
        low = nxt[1]
        c.path([(x + 0.24, y + ys[k]), (x + u, y + ys[k]), (x + u, y + low), (x + nxt[0], y + low)], color="ink", width=1.1)


def stone(c, x, y):
    coral(c, x, y - 0.27, 0.5, edge=0.6)


def old(c, x, y):
    hydra(c, x - 0.05, y - 0.26, 0.36)


STOPS = [
    (0.95, 2.62, cut, ["Two layers"]),
    (2.65, 2.62, two, ["Two forms"]),
    (0.75, 0.9, shot, ["The stinging", "cell"]),
    (1.8, 0.9, net, ["The nerve", "net"]),
    (2.75, 0.9, tree, ["The groups"]),
    (3.7, 0.9, stone, ["Stone"]),
    (4.62, 0.9, old, ["Long lives"]),
]


@figure("a1-05-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. The body: two layers, two forms. The hunt: the stinging cell, the nerve net."
            " Ways to live: the groups, stone, long lives.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn]
           + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn]
           + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.2, low)], color="muted", width=1.1, arrow="->")
    c.text((1.8, 3.28), "the body", color="mutedtext")
    c.text((1.28, 1.45), "the hunt", color="mutedtext")
    c.text((3.7, 1.45), "ways to live", color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", *title[1:]])
