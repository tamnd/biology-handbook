"""F6, Chapter 5, fig:f6-05-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_05 import NEW, gentoo, plant, say, sparrow, w
from bhb.figlib import figure, tint

W, H = w(1), 3.24
X = [0.50, 1.36, 2.22, 3.08, 3.94, 4.80]
MID, AMP = 1.62, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


def boxes(c, x, y, n, b=0.21, fills=()):
    for i in range(n):
        c.polygon([(x + i * b, y), (x + (i + 1) * b, y), (x + (i + 1) * b, y + b), (x + i * b, y + b)], fill=NEW if i in fills else "white", color="ink", width=1.0)


def parts(c, x, y, wide=0.40, high=0.42):
    c.rounded_rect(x, y, x + wide, y + high, 0.04, fill=tint("water", 0.85), color="ink", width=1.0)
    for i in range(3):
        v, r = y + (i + 0.5) * high / 3, 0.105 * high
        c.segment((x + 0.05, v), (x + 0.13, v), color="muted", width=1.2)
        c.polygon([(x + 0.17, v - r), (x + wide - 0.04, v - r), (x + wide - 0.04, v + r), (x + 0.17, v + r)], fill="white", color="ink", width=0.6)


@figure("f6-05-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with six numbered stops. One, a sparrow on a row of three boxes. Two, two small boxes "
            "that point to the same row. Three, a card of counts. Four, a penguin beside a box with three parts. "
            "Five, three such boxes in a column. Six, three nested squares with plants.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.08, W - 0.08, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    up, down = 3.08, 0.16
    # 1: a sparrow on a row of three boxes
    boxes(c, 0.17, 2.14, 3)
    sparrow(c, 0.50, 2.355, 0.52)
    say(c, 0.72, up, "a list in a slice")
    # 2: two small boxes, one row
    for v in (0.98, 0.58):
        c.rounded_rect(0.80, v - 0.09, 1.06, v + 0.09, 0.03, fill=tint("water", 0.85), color="ink", width=1.0)
    boxes(c, 1.36, 0.675, 3)
    c.arrow((1.06, 0.98), (1.34, 0.83), width=1.1)
    c.arrow((1.06, 0.58), (1.34, 0.73), width=1.1)
    say(c, 1.36, down, "two names, one row")
    # 3: a card
    c.rounded_rect(1.90, 2.16, 2.54, 2.84, 0.04, fill="white", color="ink", width=1.0)
    c.segment((2.32, 2.16), (2.32, 2.84), width=0.8)
    for j, n in enumerate((4, 2, 1)):
        v = 2.72 - j * 0.21
        c.segment((1.96, v), (2.26 - 0.04 * j, v), color="muted", width=1.4)
        for t in range(n):
            c.segment((2.365 + 0.04 * t, v - 0.055), (2.365 + 0.04 * t, v + 0.055), color="accent", width=1.1)
    say(c, 2.22, up, "a card of counts")
    # 4: a penguin and its box
    gentoo(c, 2.84, 0.40, 0.80, k=0.8)
    parts(c, 3.12, 0.55, 0.44, 0.48)
    say(c, 3.08, down, "one animal, one box")
    # 5: three such boxes in a column
    for j in range(3):
        parts(c, 3.72, 2.10 + 0.275 * j, 0.44, 0.255)
    say(c, 3.94, up, "a table of animals")
    # 6: nested squares with plants
    for s, f in ((0.72, 0.80), (0.44, 0.90), (0.22, 1.0)):
        c.polygon([(4.44, 0.36), (4.44 + s, 0.36), (4.44 + s, 0.36 + s), (4.44, 0.36 + s)], fill=tint("wall", f), color="ink", width=1.0)
    plant(c, "narrow", 4.54, 0.39, 0.15, k=0.7)
    plant(c, "flower", 4.77, 0.62, 0.20, k=0.6)
    plant(c, "fern", 5.02, 0.44, 0.27, k=0.7)
    plant(c, "round", 5.02, 0.84, 0.20, k=0.7)
    plant(c, "grass", 4.60, 0.86, 0.18, k=0.7)
    say(c, 4.66, down, "species and area")
