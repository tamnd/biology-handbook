"""F6, Chapter 3, fig:f6-03-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_03 import bean, bent, box, drawer, say, strand, w
from bhb.figlib import figure, tint

W, H = w(1), 3.10
X = [0.50, 1.36, 2.21, 3.07, 3.93, 4.76]
MID, AMP = 1.55, 0.20


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-03-chapter-map", size=(W, H), aspect="equal",
        alt="A path from left to right with six numbered stops and a small picture at each. One, one question, a bean with two arrows that part. Two, ten thousand, an open drawer with beans and an arrow that turns back. Three, along DNA, "
            "a row of letter boxes with a pointer. Four, count and add, a box into which beans fall. Five, waiting, a bean in a dish of water. Six, one step too many, a row of boxes with a dashed box after the end.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.10, W - 0.10, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    # 1: a bean at a fork
    bean(c, 0.30, 2.40, 0.34, 15)
    c.arrow((0.53, 2.46), (0.84, 2.62), width=1.1)
    c.arrow((0.53, 2.34), (0.84, 2.18), width=1.1)
    say(c, 0.56, 2.92, "one question")
    # 2: the drawer
    drawer(c, 0.98, 0.42, 0.76, 0.42, k=0.75, count=12)
    bent(c, (1.60, 0.90), (1.44, 1.04), (1.20, 1.04), (1.08, 0.90), width=1.0)
    say(c, 1.36, 0.18, "ten thousand")
    # 3: the strand
    xs = strand(c, 1.81, 2.36, "ATGC", 0.20, colours=False, ends=False)
    c.arrow((xs[2], 2.10), (xs[2], 2.33), width=1.4, color="accent")
    say(c, 2.21, 2.92, "along DNA")
    # 4: beans fall into a box
    box(c, 3.07, 0.50, 0.50, 0.28, "879")
    bean(c, 2.95, 0.98, 0.20, 30, k=0.7)
    bean(c, 3.20, 0.90, 0.20, -40, k=0.7)
    c.arrow((3.07, 0.86), (3.07, 0.67), width=1.0)
    say(c, 3.07, 0.18, "count and add")
    # 5: a bean in water
    c.polygon([(3.62, 2.42), (4.24, 2.42), (4.18, 2.18), (3.68, 2.18)], fill=tint("water", 0.72), color=None)
    bean(c, 3.93, 2.31, 0.34, 0)
    c.path([(3.60, 2.52), (3.68, 2.17), (4.18, 2.17), (4.26, 2.52)], color="ink", width=1.1)
    say(c, 3.93, 2.92, "waiting")
    # 6: one box too many
    strand(c, 4.28, 0.56, "CGA", 0.20, colours=False, ends=False)
    box(c, 5.12, 0.66, 0.20, 0.20, color="accent", dash="dashed")
    say(c, 4.70, 0.18, "one step too many")
