"""F6, Chapter 7, fig:f6-07-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_07 import cells, code, pencil, penguin, say, scissors, seedling, sheet, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
X = [0.50 + 0.858 * i for i in range(6)]
MID, AMP = 1.56, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-07-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six numbered stops: a sheet of text, a line of text with scissors, a seedling beside a "
            "table, a table with one tinted cell, a list with a pencil, and three penguins of three sizes.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.08, W - 0.08, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    top, low = 2.92, 0.20
    # 1: a sheet of text
    sheet(c, X[0] - 0.24, 2.06, 0.48, 0.64, lines=5)
    say(c, X[0], top, "a file")
    # 2: a line of text and scissors
    c.polygon([(X[1] - 0.42, 0.86), (X[1] + 0.42, 0.86), (X[1] + 0.42, 1.10), (X[1] - 0.42, 1.10)], fill="white", color="ink", width=0.9)
    code(c, X[1], 0.98, "A,3,12")
    scissors(c, X[1] + 0.01, 0.84, 0.40, 90)
    say(c, X[1], low, "commas and quotes")
    # 3: a seedling beside a table
    seedling(c, X[2] - 0.24, 2.27, 0.42, pot=0.27)
    cells(c, X[2] + 0.02, 2.66, [0.18, 0.18], 0.145, [["", ""]] * 4)
    say(c, X[2], top, "one row each")
    # 4: a table with a hole
    cells(c, X[3] - 0.30, 1.08, [0.20, 0.20, 0.20], 0.16, [["", "", ""]] * 4, tinted=((2, 1),))
    say(c, X[3], low, "the empty cell")
    # 5: a sheet with a pencil
    sheet(c, X[4] - 0.28, 2.06, 0.48, 0.64, lines=3)
    pencil(c, X[4] + 0.03, 2.20, 0.46, 48)
    say(c, X[4], top, "the decisions")
    # 6: three penguins
    for dx, kind, s in ((-0.27, "Chinstrap", 0.52), (0.0, "Adelie", 0.58), (0.27, "Gentoo", 0.70)):
        penguin(c, kind, X[5] + dx - 0.02, 0.43, s, k=0.6)
    say(c, X[5] - 0.06, low, "three groups")
