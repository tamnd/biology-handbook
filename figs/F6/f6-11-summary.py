"""F6, Chapter 11, fig:f6-11-summary (summary.md). Plant a seed, draw again, look at the spread."""

import numpy as np

from _f6_11 import GLASS, PCG, bent, die, head, penguin, rect, say, seed, w
from bhb.figlib import figure, tint

W, H = w(1), 3.30
A, B, D = 0.80, 2.60, 4.42


@figure("f6-11-summary", size=(W, H), aspect="equal",
        alt="Three pictures side by side. Plant: a seed with the number 11, and above it five dice with 6, 4, 6, 6 and 2 on a stem. Draw again: a box with four penguins of different size and an arrow down to a second box, in which the largest penguin stands twice and the "
            "smallest is missing. Look at the spread: a hill of means with a bracket marked 95 percent. Below them runs a bar with four warnings: few values, the largest value, one bird many times, a sample that leans.")
def summary(c):
    c.view(0, W, 0, H)
    for x, words in ((A, "plant"), (B, "draw again"), (D, "look at the spread")):
        head(c, x, 3.14, words)
    # the seed and the dice that grow out of it
    dice = PCG(11)
    faces = [dice.number(6) + 1 for _ in range(5)]
    spots = [(A - 0.26, 1.72), (A + 0.26, 1.96), (A - 0.26, 2.20), (A + 0.26, 2.44), (A, 2.80)]
    c.path([(A, 1.42), (A, 2.66)], color="plastid", width=2.0)
    for (x, y), n in zip(spots, faces):
        if x != A:
            c.segment((A, y - 0.10), (x, y), color="plastid", width=1.4)
        die(c, x, y, n, 0.26, 0.01, k=0.9)
    seed(c, A, 1.28, 0.46, "11")
    # two boxes with penguins
    size = {"a": 0.62, "b": 0.54, "c": 0.46, "d": 0.38}
    for y, row in ((2.30, "bdac"), (1.18, "acab")):
        c.polygon(rect(B - 0.76, y - 0.04, B + 0.76, y + 0.66), fill=GLASS, color="ink", width=1.0)
        for i, name in enumerate(row):
            penguin(c, "Gentoo", B - 0.55 + 0.36 * i, y, size[name], k=0.7)
    c.arrow((B, 2.22), (B, 1.90), color="accent", width=1.7)
    # the hill
    x = np.linspace(-2.7, 2.7, 60)
    up = 1.62 + 1.10 * np.exp(-x * x / 2)
    c.polygon(np.stack([D + 0.26 * x, up], axis=1), fill=tint("ink", 0.85), color="ink", width=1.0)
    mid = np.abs(x) < 1.96
    c.polygon([(D - 0.26 * 1.96, 1.62)] + list(np.stack([D + 0.26 * x, up], axis=1)[mid]) + [(D + 0.26 * 1.96, 1.62)], fill=tint("ink", 0.55), color=None)
    c.segment((D - 0.80, 1.62), (D + 0.80, 1.62), color="ink", width=1.0)
    c.path([(D - 0.51, 1.54), (D - 0.51, 1.46), (D + 0.51, 1.46), (D + 0.51, 1.54)], color="accent", width=1.6)
    say(c, D, 1.31, r"95\,\%", color="accent")
    # the four warnings
    c.polygon(rect(0.06, 0.08, W - 0.06, 0.86), fill=tint("accent", 0.90), color="accent", width=1.1)
    say(c, W / 2, 0.70, "no number of rounds repairs these:", color="accent")
    for x, y, words in ((1.40, 0.46, "few values"), (1.40, 0.24, "the largest value"), (3.90, 0.46, "one bird many times"), (3.90, 0.24, "a sample that leans")):
        say(c, x, y, words)
