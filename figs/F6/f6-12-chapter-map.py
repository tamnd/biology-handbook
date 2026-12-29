"""F6, Chapter 12, fig:f6-12-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_12 import ALGA, BLINKER, GLIDER, LEAF, LIVE, NEW, hexagon, lattice, say, snail, square, step, sweep, w, world
from bhb.figlib import figure, tint

W, H = w(1), 3.24
X = [0.50, 1.36, 2.22, 3.08, 3.94, 4.80]
MID, AMP = 1.62, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-12-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with six stops: a square with its neighbours, a glider, a snail on green squares, "
            "rows of letters, a lopsided shape in a grid, and a question mark between a grid and a patch of "
            "scales.")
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
    # 1: one square and its neighbours
    world(c, 0.17, 2.18, ["#..", "..#", ".#."], 0.22)
    square(c, 0.39, 2.40, 0.22, color="accent", width=2.0)
    say(c, 0.62, up, "one square, one rule")
    # 2: a glider
    world(c, 1.00, 0.42, [t[:5] for t in GLIDER[:5]], 0.145)
    say(c, 1.36, down, "a shape that glides")
    # 3: a snail on green squares
    for r in range(3):
        for k in range(4):
            bare = r == 1 and k < 2
            square(c, 1.80 + 0.21 * k, 2.18 + 0.21 * r, 0.21, fill="white" if bare else ALGA)
    snail(c, 2.24, 2.50, 0.44, 0)
    say(c, 2.28, up, "snails that graze")
    # 4: letters
    for r, text in enumerate(("abcd", "abbd", "bbbb")):
        for k, ch in enumerate(text):
            a, b = 2.74 + 0.23 * k - 0.03, 0.98 - 0.27 * r
            c.circle((a, b), 0.10, n=30, fill=NEW if ch == "b" else "white", color="ink", width=0.8)
            c.text((a, b), r"\strut\texttt{" + ch + "}")
    say(c, 3.08, down, "a gene by chance")
    # 5: the fault
    world(c, 3.60, 2.16, sweep(BLINKER, 5), 0.145)
    say(c, 3.94, up, "an unplanned rule")
    # 6: a world and a question
    world(c, 4.30, 0.52, step(BLINKER)[1:4], 0.10)
    c.text((4.66, 1.00), r"\large\strut\textbf{?}", color="accent")
    skin_of = lattice(3, 2, 0.17)
    for (r, k), (u, v) in skin_of.items():
        c.polygon(hexagon(4.93 + u, 0.50 + v, 0.098), fill=LEAF if (r + k) % 2 else LIVE, color="white", width=0.7)
    say(c, 4.72, down, "what it can tell")
