"""F6, Chapter 13, fig:f6-13-drawers (03-a-better-place-to-look.md). The word gives the number of its drawer."""

import numpy as np

from _f6_13 import DARK, WOOD, code, drawer, hops, rect, say, tile, w
from bhb.figlib import figure, tint

W, H = w(1), 3.10


@figure("f6-13-drawers", size=(W, H), aspect="equal",
        alt="On the left the word A C A. An arrow goes to a box with the words letters to number, and from there to drawer 5 "
            "in a cabinet of eight drawers numbered 0 to 7. The open drawer holds a card with A C A and place 4. A crossed "
            "dashed line shows a walk through all the drawers that is not needed.")
def drawers(c):
    c.view(0, W, 0, H)
    for i, letter in enumerate("ACA"):
        tile(c, 0.24 + 0.30 * i, 2.56, letter)
    c.arrow((1.20, 2.71), (1.58, 2.71), width=1.4)
    c.rounded_rect(1.62, 2.51, 3.04, 2.91, 0.08, fill=tint("water", 0.85), color="ink", width=1.1)
    say(c, 2.33, 2.71, "letters to number")
    x0, wide, y, high = 0.245, 0.60, 0.98, 0.62
    at = x0 + 5.5 * wide
    c.path([(3.06, 2.71), (at, 2.71), (at, 2.16)], width=1.4, arrow="->")
    code(c, at + 0.14, 2.60, "5")
    rect(c, x0 - 0.05, y - 0.05, 8 * wide + 0.10, high + 0.10, fill=WOOD, color="ink", width=1.2)
    rect(c, x0 - 0.10, y + high + 0.05, 8 * wide + 0.20, 0.07, fill=DARK, color="ink", width=0.9)
    for i in range(8):
        if i != 5:
            drawer(c, x0 + i * wide, y, wide, high, name=str(i))
    x = x0 + 5 * wide
    rect(c, x, y, wide, high, fill="ink", color="ink", width=0.8)
    rect(c, x + 0.02, y + 0.30, wide - 0.04, 0.84, fill="white", color="ink", width=1.0)
    code(c, at, y + 0.98, "ACA")
    say(c, at, y + 0.76, "place 4")
    rect(c, x - 0.03, y - 0.16, wide + 0.06, 0.46, fill="white", color="ink", width=1.3)
    say(c, at, y + 0.07, "5")
    xs = [x0 + (i + 0.5) * wide for i in range(8)]
    hops(c, xs, 0.52, 0.16, color="muted", width=1.0, dash="dashed")
    m = np.mean(xs)
    for s in (-1, 1):
        c.segment((m - 0.17, 0.60 - 0.15 * s), (m + 0.17, 0.60 + 0.15 * s), color="ink", width=2.4)
    say(c, m, 0.20, "a walk through all the drawers is not needed")
