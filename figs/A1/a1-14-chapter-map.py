"""A1, Chapter 14, fig:a1-14-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

import numpy as np

from _a1_03 import animal
from _a1_14 import CODE, MUD, SKIN, bone, dolphin, line, mudskipper, oval, pond_egg, row, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.36


def fish_on_mud(c, x, y):
    c.segment((x - 0.27, y - 0.13), (x + 0.27, y - 0.13), color="muted", width=1.6)
    mudskipper(c, x - 0.16, y - 0.12, 0.42, lift=0.15, tip=(0.8, 0.0), width=0.55)


def bones(c, x, y):
    row(c, x, y - 0.03, 0.56, n=5, high=0.11, sag=0.04, width=0.5)


def word(c, x, y):
    tips = [x - 0.18, x - 0.06, x + 0.06, x + 0.18]
    top, w1 = y + 0.08, 1.0
    line(c, (tips[2], top), (tips[2], y - 0.02), (tips[3], y - 0.02), (tips[3], top), width=w1)
    line(c, (tips[1], top), (tips[1], y - 0.1), (x + 0.12, y - 0.1), (x + 0.12, y - 0.02), width=w1)
    line(c, (tips[0], top), (tips[0], y - 0.18), (x + 0.03, y - 0.18), (x + 0.03, y - 0.1), width=w1)
    line(c, (x - 0.08, y - 0.18), (x - 0.08, y - 0.25), width=w1)
    line(c, (tips[0] - 0.03, top + 0.04), (tips[0] - 0.03, top + 0.09), (tips[2] + 0.03, top + 0.09), (tips[2] + 0.03, top + 0.04), width=1.3, color="accent")


def limb(c, x, y):
    bone(c, (x, y + 0.27), (x, y + 0.09), 0.055, SKIN, width=0.5)
    for d in (-1, 1):
        bone(c, (x + 0.035 * d, y + 0.045), (x + 0.045 * d, y - 0.09), 0.036, SKIN, width=0.5)
        for u, v in ((0.028, -0.135), (0.085, -0.13), (0.033, -0.19), (0.1, -0.185), (0.035, -0.245), (0.105, -0.235)):
            c.polygon(oval(x + u * d, y + v, 0.026, 0.024, n=16), fill="accent", color=None)


STOPS = [
    (0.75, 2.62, fish_on_mud, ["A fish", "on mud"]),
    (1.95, 2.62, bones, ["A row", "of bones"]),
    (3.2, 2.62, word, ["The word", "fish"]),
    (4.4, 2.62, limb, ["Fin", "to limb"]),
    (1.05, 0.9, lambda c, x, y: pond_egg(c, x, y, 0.26, 0.2, width=0.6), ["Skin", "and egg"]),
    (2.65, 0.9, lambda c, x, y: animal(c, "hen", x, y - 0.24, 0.46), ["Warm", "bodies"]),
    (4.25, 0.9, lambda c, x, y: dolphin(c, x - 0.24, y, 0.5, width=0.6), ["Back to", "the sea"]),
]


@figure("a1-14-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven stops in two rows, each with a small drawing: a mudskipper on mud, five vertebrae with discs, a small tree with a bracket, one bone and two and many, an"
            " egg with an embryo, a hen, and a dolphin.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top, low, mid = 2.62, 0.9, 1.72
    turn = np.radians(np.linspace(0, 90, 10))
    r, xr, xl = 0.16, 5.14, 0.17
    c.path([(0.2, top)] + [(xr - r + r * np.sin(t), top - r + r * np.cos(t)) for t in turn] + [(xr - r + r * np.cos(t), mid + r - r * np.sin(t)) for t in turn]
           + [(xl + r - r * np.sin(t), mid - r + r * np.cos(t)) for t in turn] + [(xl + r - r * np.cos(t), low + r - r * np.sin(t)) for t in turn] + [(5.24, low)],
           color="muted", width=1.1, arrow="->")
    for x, y, t in ((1.35, 3.28, "the backbone at work"), (3.8, 3.28, "fishes and legs"), (2.65, 1.5, "on land, and back")):
        say(c, x, y, t, color="mutedtext")
    for k, (x, y, draw, title) in enumerate(STOPS):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.13, [f"{k + 1}~~{title[0]}", title[1]])
