"""E4, Chapter 2, fig:e4-02-mould-and-cast (03-a-leaf-in-river-clay.md). What can happen to a shell in mud. Drawn from the
definitions in the text; the shell is no particular species."""

import numpy as np

from _e4_02 import CLAY, GREY, LAST, say, snail, w
from bhb.figlib import figure, tint

W, H = w(1), 3.1


def block(c, x, y, s=1.18):
    c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=CLAY, color="ink", width=0.8)
    for k in (0.2, 0.42, 0.63, 0.84):
        xs = np.linspace(x, x + s, 30)
        c.path(np.stack([xs, y + k * s + 0.012 * np.sin(7 * (xs - x) + 9 * k)], 1), color=GREY, width=0.35)


@figure("e4-02-mould-and-cast", size=(W, H), aspect="equal",
        alt="On the left a snail shell lies in mud. Three arrows lead to three results. Above: the shell is still there and its walls are full of new mineral. Middle right: the shell has dissolved and an empty hole with"
            " its shape is left, the mould. An arrow leads from the mould to a last picture: the hole is full of a new mineral, the cast.")
def shell(c):
    c.view(0, W, 0, H)
    s = 1.18
    A, B, C, D = (0.05, 0.95), (2.05, 1.86), (2.05, 0.1), (4.06, 0.1)
    for x, y in (A, B, C, D):
        block(c, x, y)
    snail(c, A[0] + 0.59, A[1] + 0.17, 0.86)
    snail(c, B[0] + 0.59, B[1] + 0.17, 0.86, fill=LAST)
    snail(c, C[0] + 0.59, C[1] + 0.17, 0.86, fill=tint("ink", 0.12), lines=False)
    snail(c, D[0] + 0.59, D[1] + 0.17, 0.86, fill=LAST)
    c.arrow((A[0] + s + 0.05, 1.75), (B[0] - 0.06, 2.3), width=1.1)
    c.arrow((A[0] + s + 0.05, 1.3), (C[0] - 0.06, 0.8), width=1.1)
    c.arrow((C[0] + s + 0.08, 0.69), (D[0] - 0.08, 0.69), width=1.1)
    say(c, A[0] + 0.59, A[1] - 0.15, "a shell in mud")
    say(c, B[0] + s + 0.12, B[1] + 0.86, ["mineral fills the pores", "of the shell, or takes", "its place grain by grain"], pos="right")
    say(c, C[0] + 0.59, C[1] + s + 0.13, "the shell dissolves: a mould")
    say(c, D[0] + 0.59, D[1] + s + 0.13, "the hole fills: a cast")
