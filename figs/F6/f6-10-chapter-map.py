"""F6, Chapter 10, fig:f6-10-chapter-map (index.md). Seven stops on a winding path."""

import numpy as np

from _f6_10 import birds, mark, pixels, rect, ruler, say, seedling, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
X = [0.44 + 0.735 * i for i in range(7)]
MID, AMP = 1.56, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-10-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven numbered stops and a small picture at each. One, a place, a ruler with a dot between its "
            "ends. Two, words, a round dish with three brown colonies, a large one to the lower right, a middle one to the "
            "upper left and a small one to the upper right. Three, axes, a bean plant beside an axis with ticks. Four, all "
            "points, a cloud of small dots. Five, colours, a circle, a square and a triangle. Six, badly or well, a short "
            "and a long bar. Seven, a photo, a leaf laid over a grid of squares.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.06, W - 0.06, 200)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    top, low = 2.94, 0.20
    # 1: a ruler with a dot
    ruler(c, (X[0] - 0.36, 2.36), (X[0] + 0.36, 2.36), 0.20, 20)
    c.circle((X[0] - 0.12, 2.42), 0.055, fill="series1", color="ink", width=0.6)
    say(c, X[0], top, "a place")
    # 2: the dish of section 2, with y downwards as in its file
    r = 0.36
    c.circle((X[1], 0.78), r, n=60, fill="white", color="ink", width=1.2)
    for a, b, size in ((32, 35, 6), (64, 28, 3), (58, 66, 9)):
        c.circle((X[1] + (a - 50) / 45 * r, 0.78 - (b - 50) / 45 * r), size / 45 * r, fill="series2", color=None)
    say(c, X[1], low, "words")
    # 3: a bean plant beside an axis
    seedling(c, X[2] + 0.13, 2.26, 0.50, pot=0.28, k=0.8)
    c.arrow((X[2] - 0.22, 2.04), (X[2] - 0.22, 2.80), width=1.0)
    for i in range(1, 5):
        c.segment((X[2] - 0.28, 2.04 + 0.14 * i), (X[2] - 0.22, 2.04 + 0.14 * i), color="ink", width=0.9)
    say(c, X[2], top, "axes")
    # 4: the cloud of the penguins
    c.segment((X[3] - 0.34, 0.44), (X[3] + 0.34, 0.44), color="ink", width=0.9)
    c.segment((X[3] - 0.34, 0.44), (X[3] - 0.34, 1.10), color="ink", width=0.9)
    for _, a, b in birds():
        c.circle((X[3] - 0.34 + (a - 170) / 65 * 0.68, 0.44 + (b - 2500) / 4000 * 0.64), 0.012, n=8, fill=tint("ink", 0.35), color=None)
    say(c, X[3], low, "all points")
    # 5: the three signs
    for dx, dy, kind in ((-0.19, 0.12, "Adelie"), (0.19, 0.12, "Chinstrap"), (0.0, -0.18, "Gentoo")):
        mark(c, X[4] + dx, 2.40 + dy, kind, 0.12, width=1.0)
    say(c, X[4], top, "colours")
    # 6: a short bar and a long bar
    rect(c, X[5] - 0.23, 0.44, X[5] - 0.05, 0.54, fill=tint("ink", 0.60))
    rect(c, X[5] + 0.07, 0.44, X[5] + 0.25, 1.10, fill=tint("ink", 0.60))
    c.segment((X[5] - 0.32, 0.44), (X[5] + 0.34, 0.44), color="ink", width=1.0)
    say(c, X[5], low, "badly or well")
    # 7: the leaf in pixels
    pixels(c, X[6] - 0.36, 2.61, 0.030, range(24), range(14), line="white", width=0.25)
    say(c, X[6], top, "a photo")
