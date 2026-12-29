"""F6, Chapter 14, fig:f6-14-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_14 import HOLE, box, cells, code, penguin, say, sheet, tick, w
from bhb.figlib import figure, tint

W, H = w(1), 3.12
X = [0.50 + 0.858 * i for i in range(6)]
MID, AMP = 1.56, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-14-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six numbered stops: a page with cells, two brackets of two languages, a row of three boxes, "
            "a penguin beside a table, three cells with the numbers 1, 3 and 2, and a sheet with a tick.")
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
    # 1: a page with cells
    sheet(c, X[0] - 0.26, 2.04, 0.54, 0.70)
    for i in range(3):
        y = 2.56 - 0.17 * i
        c.polygon([(X[0] - 0.13, y - 0.10), (X[0] + 0.20, y - 0.10), (X[0] + 0.20, y), (X[0] - 0.13, y)], fill="white" if i < 2 else HOLE, color="ink", width=0.7)
        c.circle((X[0] - 0.19, y - 0.05), 0.022, n=14, fill="ink", color=None)
    say(c, X[0], top, "a notebook")
    # 2: the marks of two languages
    code(c, X[1] - 0.22, 0.98, r"\{~\}")
    code(c, X[1] + 0.24, 0.98, "def~:")
    c.segment((X[1], 0.82), (X[1], 1.14), color="muted", width=0.9)
    say(c, X[1] - 0.22, 0.66, "Go")
    say(c, X[1] + 0.24, 0.66, "Python")
    say(c, X[1], low, "two languages")
    # 3: a whole column
    for i in range(3):
        box(c, X[2] - 0.32, 2.50 - 0.18 * i, 0.22, 0.18, "")
        box(c, X[2] + 0.14, 2.50 - 0.18 * i, 0.22, 0.18, "", fill=HOLE)
    c.arrow((X[2] - 0.07, 2.41), (X[2] + 0.11, 2.41), width=1.2)
    say(c, X[2] + 0.02, top, "a whole column")
    # 4: a penguin beside a table
    penguin(c, "Adelie", X[3] - 0.24, 0.46, 0.66, k=0.7)
    cells(c, X[3] - 0.02, 1.08, [0.19, 0.19], 0.14, [["", ""]] * 4, tinted=((2, 1),))
    say(c, X[3], low, "the penguins")
    # 5: cells out of order
    for i, n in enumerate((1, 3, 2)):
        y = 2.68 - 0.22 * i
        c.polygon([(X[4] - 0.08, y - 0.17), (X[4] + 0.30, y - 0.17), (X[4] + 0.30, y), (X[4] - 0.08, y)], fill="white", color="ink", width=0.8)
        code(c, X[4] - 0.22, y - 0.085, f"[{n}]")
    say(c, X[4], top, "out of order")
    # 6: a sheet with a tick
    sheet(c, X[5] - 0.28, 0.46, 0.50, 0.66, lines=3)
    tick(c, X[5] + 0.10, 0.62, 0.30)
    say(c, X[5] - 0.04, low, "a test")
