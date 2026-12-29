"""E4, Chapter 10, fig:e4-10-chapter-map (index.md). The six stops of the chapter in two rows, each with a small drawing."""

import math

import numpy as np

from _e4_10 import CODE, GREY, MANY, MUD, ONE, PALE, TWO, acanthostega, bone, curve, fish, frame, helix, oval, rod, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
R = 0.38
PAGE = frame(0, 0, 1)


def a_fish(c, x, y):
    fish(c, x - 0.2, y, 0.62, width=0.5)


def prop(c, x, y):
    c.segment((x - 0.3, y - 0.19), (x + 0.3, y - 0.19), color="muted", width=1.8)
    c.polygon([(x - 0.06, y - 0.12), (x - 0.29, y - 0.165), (x - 0.29, y - 0.18), (x - 0.03, y - 0.18)], fill=PALE, color="ink", width=0.4)
    bone(c, PAGE, rod((x - 0.03, y - 0.13), (x - 0.15, y - 0.155), 0.05, 0.035), MANY, 0.5)
    bone(c, PAGE, rod((x + 0.13, y + 0.04), (x - 0.02, y - 0.12), 0.07, 0.06), TWO, 0.5)
    bone(c, PAGE, rod((x + 0.0, y + 0.26), (x + 0.12, y + 0.06), 0.1, 0.085), ONE, 0.5)


def hand(c, x, y):
    acanthostega(c, frame(x - 0.01, y + 0.27 + 0.0, 0.07), width=0.4)


def under(c, x, y):
    t = np.linspace(-0.31, 0.31, 40)
    c.path([(x + u, y + 0.17 + 0.022 * math.sin(20 * u)) for u in t], color="water", width=1.6)
    acanthostega(c, frame(x - 0.01, y + 0.1, 0.05), width=0.35)


def pits(c, x, y):
    for k in range(4):
        for sgn in (-1, 1):
            c.polygon(oval(x - 0.24 + 0.15 * k + (0.06 if sgn > 0 else 0), y + 0.1 * sgn, 0.05, 0.038, n=20), fill=tint("ink", 0.6), color="ink", width=0.6)


def genes(c, x, y):
    helix(c, x - 0.03, y + 0.13, 0.5, 0.13, 1.5, 1.1)
    root = np.array([x - 0.16, y - 0.12])
    fan = [root + (0.36 * math.cos(a), 0.36 * math.sin(a)) for a in np.radians(np.linspace(-26, 26, 7))]
    c.polygon([root, *fan], fill=PALE, color=None)
    for q in fan:
        c.path([root + 0.3 * (q - root), q], color=GREY, width=0.6)
    for a in (-16, 16):
        d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        bone(c, PAGE, rod(root + 0.01 * d, root + 0.13 * d, 0.045, 0.05), MANY, 0.4)


STOPS = [
    (0.85, 2.6, a_fish, ["A fish", "with an arm"]),
    (2.6, 2.6, prop, ["A fin", "that props"]),
    (4.35, 2.6, hand, ["Eight", "fingers"]),
    (0.95, 0.88, under, ["Limbs", "under water"]),
    (2.6, 0.88, pits, ["Tracks", "in a quarry"]),
    (4.2, 0.88, genes, ["Fingers", "and genes"]),
]


@figure("e4-10-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six stops in two rows, each with a small drawing: a fish, a bent fin on the ground, a hand with eight digits, a limb below a wavy line, two rows of pits, and a double"
            " helix beside a fin. Stops 1 to 3 have the heading bones, stop 4 the heading use, stops 5 and 6 the heading tracks and genes.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.6, 0.88, 1.7
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    for x, y, t in ((2.6, 3.26, "bones"), (0.95, 1.46, "use"), (3.4, 1.46, "tracks and genes")):
        say(c, x, y, t, color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])


