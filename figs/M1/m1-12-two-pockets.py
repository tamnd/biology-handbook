"""M1, Chapter 12, fig:m1-12-two-pockets. The pocket of chymotrypsin takes an oily ring, the pocket of trypsin a long
side chain with a positive charge."""

import numpy as np
from _m1_12 import ENZ, MINUS, OILY, PLUS, POLAR, RED, SUB, inch, wall
from bhb.figlib import figure, tint

X, FLOOR = 1.05, 0.34  # the middle of the pocket and its bottom


def site(c):
    """The enzyme with its pocket, and the protein chain across the mouth with the bond that is cut."""
    inch(c, 0.945)
    wall(c, [(0.04, 0.02), (0.04, 1.02), (0.30, 1.12), (0.66, 1.10), (0.76, 0.92), (0.76, 0.50), (0.86, 0.32),
             (1.24, 0.32), (1.34, 0.50), (1.34, 0.92), (1.44, 1.10), (1.90, 1.12), (2.40, 1.04), (2.42, 0.02),
             (1.2, -0.05)])
    for x in np.arange(X - 0.80, X + 1.21, 0.40):
        c.circle((x, 1.34), 0.115, fill=tint(SUB, 0.75), color=SUB, width=0.9)
        if x < X + 1.1:
            c.path([(x + 0.115, 1.34), (x + 0.285, 1.34)], color=SUB, width=1.4)
    c.path([(X + 0.20, 1.39), (X + 0.13, 1.56), (X + 0.27, 1.56)], closed=True, color=RED, fill=RED, width=0.4)


def oily(c, spots):
    for x, y in spots:
        c.circle((x, y), 0.085, fill=OILY, color=ENZ, width=0.7)


@figure("m1-12-two-pockets", size=(5.08, 2.2), panels=2, share=True,
        alt="Two pockets in a plum enzyme, open to the top, with a blue protein chain across the mouth. Panel a,"
            " chymotrypsin: the ring of a phenylalanine lies between oily side chains, and at the bottom sits a"
            " serine, marked S. Panel b, trypsin: the long chain of a lysine with a plus sign reaches down to an"
            " aspartate with a minus sign. In both a red wedge marks the bond that is cut.")
def draw(a, b):
    site(a)
    oily(a, [(0.66, 0.84), (0.66, 0.58), (1.44, 0.84), (1.44, 0.58)])
    a.path([(X, 1.225), (X, 1.00)], color=SUB, width=1.6)
    r = 0.17
    a.path([(X + r * np.sin(t), 0.83 + r * np.cos(t)) for t in np.arange(6) * np.pi / 3], closed=True, color=SUB,
           fill=tint(SUB, 0.8), width=1.6)
    a.circle((X, 0.83), 0.085, color=SUB, width=0.8)
    a.circle((X, 0.24), 0.105, fill=POLAR, color=ENZ, width=0.8)
    a.label((X, 0.24), r"\mathrm{S}", pos="center")
    a.caption = "chymotrypsin"

    site(b)
    b.spline([(X, 1.225), (X - 0.06, 1.10), (X + 0.06, 0.97), (X - 0.06, 0.84), (X + 0.05, 0.71), (X, 0.62)], color=SUB,
             width=1.6)
    b.circle((X, 0.52), 0.105, fill=PLUS, color=SUB, width=0.9)
    b.label((X, 0.52), "+", pos="center")
    b.circle((X, 0.24), 0.105, fill=MINUS, color=ENZ, width=0.8)
    b.label((X, 0.24), "-", pos="center")
    b.caption = "trypsin"
