"""E4, Chapter 16, fig:e4-16-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_16 import GREY, box, brachiopod, counters, curve, latimeria, line, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.36


def a_list(c, x, y):
    box(c, x - 0.17, y - 0.23, x + 0.17, y + 0.23, "white", width=0.9)
    for k in range(6):
        line(c, (x - 0.12, y + 0.17 - 0.068 * k), (x + (0.11, 0.05, 0.09, 0.02, 0.10, 0.06)[k], y + 0.17 - 0.068 * k), color=GREY, width=1.0)


def shells(c, x, y):
    for dx, dy in ((-0.13, 0.06), (0.13, 0.06), (-0.13, -0.18), (0.13, -0.18)):
        brachiopod(c, x + dx, y + dy, 0.21, ribs=6, width=0.5)


def curves(c, x, y):
    line(c, (x - 0.23, y + 0.2), (x - 0.23, y - 0.17), (x + 0.25, y - 0.17), width=0.9)
    c.path(curve([(x - 0.21, y - 0.10), (x - 0.10, y - 0.01), (x + 0.02, y - 0.04), (x + 0.12, y + 0.09), (x + 0.23, y + 0.21)], 8), color=GREY, width=1.4)
    c.path(curve([(x - 0.21, y - 0.12), (x - 0.10, y - 0.07), (x + 0.02, y - 0.09), (x + 0.12, y - 0.03), (x + 0.23, y + 0.0)], 8), color="accent", width=1.6)


def losses(c, x, y):
    line(c, (x - 0.27, y - 0.17), (x + 0.27, y - 0.17), width=0.9)
    for k, h in enumerate((0.07, 0.30, 0.08, 0.26, 0.05, 0.09, 0.38, 0.25, 0.06, 0.05, 0.28, 0.06)):
        box(c, x - 0.24 + 0.04 * k, y - 0.17, x - 0.207 + 0.04 * k, y - 0.17 + h, "accent" if h > 0.2 else GREY, color=None)


def fish(c, x, y):
    latimeria(c, x - 0.31, y, 0.62, width=0.5)


def crowd(c, x, y):
    line(c, (x - 0.24, y - 0.21), (x + 0.24, y - 0.21), width=1.6)
    counters(c, x, y - 0.20, [5, 3, 1], 0.09, wide=5, gap=0.04)


def news(c, x, y):
    box(c, x - 0.2, y - 0.23, x + 0.2, y + 0.23, "white", width=0.9)
    line(c, (x - 0.15, y + 0.15), (x + 0.15, y + 0.15), width=2.4)
    box(c, x - 0.15, y - 0.04, x + 0.0, y + 0.09, tint("accent", 0.6), width=0.5)
    for k in range(3):
        line(c, (x + 0.04, y + 0.08 - 0.055 * k), (x + 0.15, y + 0.08 - 0.055 * k), color=GREY, width=0.9)
    for k in range(2):
        line(c, (x - 0.15, y - 0.10 - 0.06 * k), (x + 0.15 - 0.08 * k, y - 0.10 - 0.06 * k), color=GREY, width=0.9)


STOPS = [
    (0.8, 2.62, a_list, ["A list from", "the library"]),
    (2.55, 2.62, shells, ["More shells,", "more kinds"]),
    (4.3, 2.62, curves, ["The curve,", "counted twice"]),
    (0.75, 0.9, losses, ["Five", "losses"]),
    (1.98, 0.9, fish, ["A fish", "that lasted"]),
    (3.22, 0.9, crowd, ["Is there", "a direction?"]),
    (4.45, 0.9, news, ["A news", "story"]),
]


@figure("e4-16-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows. The upper row has the heading how we count: a list, more shells and more kinds, the curve. The lower row has the heading what we then see: "
            "five losses, a fish that lasted, a direction, a news story.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    say(c, 2.55, 3.28, "how we count", color="mutedtext")
    say(c, 2.6, 1.5, "what we then see", color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
