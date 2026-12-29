"""F6, Chapter 13, fig:f6-13-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_13 import NEW, WOOD, drawer, rect, ring, say, w, watch
from bhb.figlib import figure, tint

W, H = w(1), 3.24
X = [0.50, 1.36, 2.22, 3.08, 3.94, 4.80]
MID, AMP = 1.62, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-13-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with six numbered stops. One, a short word on a long ribbon. Two, five dots joined by all their "
            "lines. Three, a cabinet with one open drawer. Four, a watch above a bar with one long part. Five, four small "
            "ribbons that lead to one box. Six, a flag.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.08, W - 0.08, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    up, down = 3.06, 0.18
    # 1: a word on a ribbon
    for i in range(9):
        rect(c, 0.10 + 0.11 * i, 2.52, 0.11, 0.17, fill="white", color="ink", width=0.8)
    for i in range(3):
        rect(c, 0.32 + 0.11 * i, 2.26, 0.11, 0.17, fill=NEW, color="ink", width=0.9)
    c.arrow((0.70, 2.345), (1.06, 2.345), color="accent", width=1.4)
    say(c, 0.62, up, "a long walk")
    # 2: all pairs
    ring(c, 1.36, 0.82, 0.36, 5, width=1.0)
    say(c, 1.36, down, "count the steps")
    # 3: a cabinet
    rect(c, 1.86, 2.08, 0.72, 0.72, fill=WOOD, color="ink", width=1.0)
    for r in range(3):
        for k in range(3):
            if (r, k) != (1, 1):
                drawer(c, 1.89 + 0.22 * k, 2.11 + 0.22 * r, 0.22, 0.22, k=0.7)
    rect(c, 2.11, 2.33, 0.22, 0.22, fill=tint("ink", 0.35), color="ink", width=0.7)
    rect(c, 2.14, 2.36, 0.16, 0.24, fill="white", color="ink", width=0.8)
    rect(c, 2.09, 2.25, 0.26, 0.18, fill=tint("membrane", 0.80), color="ink", width=0.9)
    c.circle((2.22, 2.34), 0.016, fill="ink", color=None, n=12)
    say(c, 2.22, up, "the right drawer")
    # 4: a watch and a bar
    watch(c, 3.08, 0.93, 0.21, k=0.8)
    for a, b, f in ((0, 0.04, "white"), (0.04, 0.68, NEW), (0.68, 0.82, "white"), (0.82, 0.90, "white")):
        rect(c, 2.63 + a, 0.42, b - a, 0.17, fill=f, color="ink", width=0.9)
    say(c, 3.08, down, "measure first")
    # 5: four ribbons, one box
    for j in range(4):
        v = 2.08 + 0.20 * j
        for i in range(4):
            rect(c, 3.50 + 0.10 * i, v, 0.10, 0.13, fill="white", color="ink", width=0.7)
        c.arrow((3.93, v + 0.065), (4.17, 2.33 + 0.045 * j), width=0.9)
    rect(c, 4.20, 2.28, 0.24, 0.24, fill=NEW, color="ink", width=1.1)
    say(c, 3.94, up, "many hands")
    # 6: a flag
    c.segment((4.66, 0.40), (4.66, 1.16), color="ink", width=1.8)
    c.polygon([(4.67, 1.15), (5.06, 1.02), (4.67, 0.86)], fill="accent", color="ink", width=0.9)
    c.segment((4.50, 0.40), (4.96, 0.40), color=tint("plastid", 0.2), width=2.4)
    say(c, 4.74, down, "fast enough")
