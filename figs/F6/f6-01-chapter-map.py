"""F6, Chapter 1, fig:f6-01-chapter-map (index.md). Five stops on a winding path."""

import numpy as np

from _f6_01 import CELL, envelope, pencil, printed, program, say, screen, sheet, w, yeast
from bhb.figlib import figure, tint

W, H = w(1), 3.12
X = [0.62, 1.63, 2.65, 3.66, 4.62]
MID, AMP = 1.56, 0.20


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-01-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with five numbered stops and a small picture at each. One, a recipe, a sheet of paper with a drawn cell. Two, a first program, a screen that shows a yeast cell made of signs. Three, one word changed, a "
            "yeast cell with a pencil. Four, an error message, an open envelope. Five, from source to machine, a sheet of text with an arrow to a dark block.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.12, W - 0.12, 160)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    # 1: a sheet with a drawn cell
    sheet(c, 0.34, 2.02, 0.56, 0.70, rows=())
    yeast(c, 0.60, 2.27, 0.30, k=0.6, fine=False)
    say(c, 0.62, 2.90, "a recipe")
    # 2: the screen
    g = screen(c, 1.11, 0.54, 1.04, 0.66)
    printed(c, g, CELL, 0.069, width=0.7, top=g[3] - 0.065)
    say(c, 1.63, 0.22, "a first program")
    # 3: a cell and a pencil
    yeast(c, 2.52, 2.27, 0.46, k=0.8)
    pencil(c, 2.80, 2.28, 0.52, 50)
    say(c, 2.65, 2.90, "one word changed")
    # 4: the open envelope
    envelope(c, 3.30, 0.50, 0.72, 0.42, opened=True)
    say(c, 3.66, 0.22, "an error message")
    # 5: from the text to the block
    sheet(c, 3.94, 2.10, 0.42, 0.54, k=0.8)
    c.arrow((4.42, 2.37), (4.70, 2.37), width=1.2)
    program(c, 4.76, 2.14, 0.42, 0.46, k=0.8)
    say(c, 4.54, 2.90, "from source to machine")
