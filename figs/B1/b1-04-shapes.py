"""B1, Chapter 4, fig:b1-04-shapes (section 2). Cells of one volume in six shapes, with the food that arrives by diffusion."""

import numpy as np

from _b1_04 import CODE, SHADE, bar, curve, oval, rod, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.32
S = 0.445         # inches for one micrometre
V = 1.0           # cubic micrometres


def spheroid(k):
    """The length and the width of a smooth long body of the volume V that is k times as long as wide."""
    b = (6 * V / (np.pi * k)) ** (1 / 3)
    return k * b, b


def gain(k):
    """The food by diffusion for a prolate spheroid, compared with the ball of the same volume."""
    if k == 1:
        return 1.0
    e = np.sqrt(1 - 1 / k ** 2)
    a = spheroid(k)[0] / 2
    return a * e / np.arctanh(e) / (spheroid(1)[0] / 2)


@figure("b1-04-shapes", size=(W, H), aspect="equal",
        alt="Six outlines of cells with the same volume, drawn to one scale with a bar of 2 micrometres: a ball marked 1, a short rod of two widths marked "
            "1.04, a rod of five widths marked 1.25, a rod of ten widths marked 1.54, a thread of twenty widths marked 2.0, and a short curved cell with a long "
            "thin stalk marked with a question mark.")
def shapes(c):
    c.view(0, W, 0, H)
    for k, words in ((1, "1"), (2, "1.04"), (5, "1.25"), (10, "1.54"), (20, "2.0")):
        assert abs(gain(k) - float(words)) < 0.03
        a, b = (S * v for v in spheroid(k))
        x, y = {1: (0.36, 1.96), 2: (1.38, 1.96), 5: (3.05, 1.96), 10: (1.42, 1.23), 20: (2.13, 0.52)}[k]
        c.polygon(oval(x, y, a / 2, b / 2, 90), fill=SHADE, color="ink", width=1.1)
        say(c, x, y - b / 2 - 0.03, words, pos="below", gap=0.5)
    x = 3.05
    y = 1.24
    c.path(curve([(x + 0.00, y - 0.10), (x + 0.5, y - 0.13), (x + 1.0, y - 0.08), (x + 5 * S - 0.86, y + 0.03)], 60), color="ink", width=0.1 * S * 72)
    c.polygon(rod([(x + 5 * S - 0.90, y + 0.01), (x + 5 * S - 0.48, y + 0.16), (x + 5 * S - 0.04, y + 0.10)], 0.83 * S), fill=SHADE, color="ink", width=1.1)
    say(c, x + 5 * S - 0.40, y - 0.12, "?", pos="below", gap=0.5)
    bar(c, W - 2 * S - 0.06, 0.42, 2 * S, r"2\,$\mu$m")
