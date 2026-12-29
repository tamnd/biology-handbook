"""F6, Chapter 1, fig:f6-01-change-loop (03-one-word-changed.md). Change one thing, predict, run, compare."""

import numpy as np

from _f6_01 import CELL, head, pencil, printed, say, screen, sheet, signs, w
from bhb.figlib import figure

W, H = w(0.85), 3.30
CX, CY, RX, RY = W / 2, 1.70, 1.30, 0.98


def way(c, a0, a1):
    t = np.radians(np.linspace(a0, a1, 40))
    p = np.stack([CX + RX * np.cos(t), CY + RY * np.sin(t)], axis=1)
    c.path(p[:-4], color="accent", width=1.8)
    c.arrow(p[-6], p[-1], color="accent", width=1.8)


def guess(c, x, y, s):
    """The sheet with the sketch of the cell that you expect."""
    sheet(c, x, y, 0.70 * s, 0.86 * s, rows=())
    signs(c, x + 0.045 * s, y + 0.66 * s, CELL, 0.045 * s, 0.090 * s, color="muted", width=0.9)


@figure("f6-01-change-loop", size=(W, H), aspect="equal",
        alt="A round with four stops joined by arrows. At the top, change one thing, with a pencil. On the right, predict, with a sheet of paper that has a sketch of a yeast cell with a question mark. At the bottom, run, with a screen. "
            "On the left, compare, with the sketch and the screen side by side. An arrow leads from compare back to change one thing.")
def change_loop(c):
    c.view(0, W, 0, H)
    # top: one line of the text changes
    sheet(c, CX - 0.26, 2.22, 0.54, 0.70, rows=((0, 0.5), (0, 0.7), None, None, (1, 0.6), (1, 0.45), (0, 0.1)))
    c.segment((CX - 0.19, 2.55), (CX + 0.13, 2.55), color="accent", width=2.0)
    pencil(c, CX + 0.155, 2.565, 0.62, 38)
    head(c, CX, 3.14, "change one thing")
    way(c, 62, 34)
    # right: the guess
    guess(c, W - 1.05, 1.42, 1.0)
    say(c, W - 0.20, 1.86, r"\textbf{?}", color="accent")
    head(c, W - 0.70, 1.26, "predict")
    way(c, -40, -66)
    # bottom: the run
    g = screen(c, CX - 0.45, 0.46, 0.90, 0.76)
    printed(c, g, CELL, 0.082, width=0.8, top=g[3] - 0.075)
    head(c, CX, 0.13, "run")
    way(c, 246, 220)
    # left: both beside each other
    guess(c, 0.04, 1.47, 0.86)
    g = screen(c, 0.74, 1.50, 0.76, 0.66)
    printed(c, g, CELL, 0.069, width=0.7, top=g[3] - 0.065)
    head(c, 0.75, 1.22, "compare")
    way(c, 146, 118)
