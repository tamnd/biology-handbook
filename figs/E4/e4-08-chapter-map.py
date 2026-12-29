"""E4, Chapter 8, fig:e4-08-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _e4_08 import W, cone, curve, lamp_shell, put, say, small_fish, trilobite
from bhb.figlib import figure, tint

H, R = 3.5, 0.36


def hill(c, x, y):
    lamp_shell(c, x, y - 0.13, 0.46, ribs=9, width=0.7)


def cover(c, x, y):
    trilobite(c, x, y, 0.58, 90, rings=8, width=0.55, detail=False)


def long_shell(c, x, y):
    cone(c, (x - 0.24, y + 0.20), (x + 0.19, y - 0.16), 0.17, bands=8, width=0.7)


def bars(c, x, y, heights, wide, fills):
    x0 = x - wide * len(heights) / 2
    for k, h in enumerate(heights):
        c.polygon([(x0 + wide * k, y - 0.2), (x0 + wide * (k + 0.82), y - 0.2), (x0 + wide * (k + 0.82), y - 0.2 + h), (x0 + wide * k, y - 0.2 + h)], fill=fills[k % len(fills)], color="ink", width=0.6)


def scratches(c, x, y):
    edge = put(curve([(-0.27, -0.10), (-0.17, 0.12), (0.06, 0.18), (0.26, 0.08), (0.24, -0.10), (0.0, -0.19)], 8, True), x, y)
    c.polygon(edge, fill=tint("muted", 0.6), color="ink", width=0.8)
    for a, b, d in ((-0.18, 0.02, 0.30), (-0.17, -0.06, 0.34), (-0.04, 0.09, 0.22), (-0.02, -0.12, 0.17), (-0.10, 0.055, 0.18)):
        c.segment((x + a, y + b), (x + a + d, y + b + 0.035), color="ink", width=0.9)


RISE, LOSS = [tint("membrane", 0.5)], [tint("membrane", 0.72), "membrane"]
STOPS = [
    (0.75, 2.62, hill, ["A hill", "of shells"]),
    (1.95, 2.62, cover, ["Trilobites", "in a queue"]),
    (3.2, 2.62, long_shell, ["Long", "shells"]),
    (4.4, 2.62, lambda c, x, y: bars(c, x, y, (0.08, 0.15, 0.27, 0.40), 0.11, RISE), ["The", "rise"]),
    (1.05, 0.9, scratches, ["Ice on", "the Sahara"]),
    (2.65, 0.9, lambda c, x, y: bars(c, x, y, (0.13, 0.42), 0.19, LOSS), ["The normal", "rate"]),
    (4.25, 0.9, small_fish, ["Jaws", "and reefs"]),
]


@figure("e4-08-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a ribbed shell, a trilobite, a straight cone, rising bars, scratched rock, a low and a high bar, and a fish.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    for x, y, t in ((2.58, 3.28, "a sea that fills"), (2.65, 1.5, "a sea that empties, and who came after")):
        say(c, x, y, t, color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
