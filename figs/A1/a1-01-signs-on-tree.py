"""A1, Chapter 1, fig:a1-01-signs-on-tree (05-where-the-signs-fail.md). Eight living things on a tree and the four signs
beside them. The tree follows the sources of the section; the lengths of the lines have no meaning."""

import numpy as np

from _a1_01 import CODE, fork, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
ROWS = [("Human", "1111"), ("Breadcrumb sponge", "1111"), ("\\textit{S. rosetta}", "h10h"), ("Mushroom", "1100"),
        ("\\textit{Dictyostelium}", "h10h"), ("Oak", "1010"), ("Venus flytrap", "1h10"), ("\\textit{Volvox}", "101h")]
HEADS = (["many", "cells"], ["feeds on", "others"], ["ball of", "cells"], ["bare cells", "that move"])
COLS = (3.05, 3.68, 4.27, 4.92)
R = 0.09


def height(k):
    return 2.78 - 0.355 * k


def mark(c, x, y, what):
    c.circle((x, y), R, color="ink", width=0.9, fill="ink" if what == "1" else "white")
    if what == "h":
        t = np.linspace(np.pi / 2, 3 * np.pi / 2, 16)
        c.polygon(np.stack([x + R * np.cos(t), y + R * np.sin(t)], axis=1), fill="ink", color=None)


@figure("a1-01-signs-on-tree", size=(W, H), aspect="equal",
        alt="A tree with eight tips: human and breadcrumb sponge in a box named animals, S. rosetta, mushroom, Dictyostelium, and a"
            " branch with oak, flytrap and Volvox. Beside each tip four circles show the four signs: full, half or open.")
def signs_on_tree(c):
    c.view(0, W, 0, H)
    y = [height(k) for k in range(8)]
    c.rounded_rect(1.0, y[1] - 0.16, 2.72, y[0] + 0.16, 0.05, color="accent", width=0.9, fill=tint("accent", 0.88))
    e = 1.36
    m = fork(c, 1.15, [y[0], y[1]], e, stem=0.9)
    m = fork(c, 0.9, [m, y[2]], [0.9, e], stem=0.68)
    m = fork(c, 0.68, [m, y[3]], [0.68, e], stem=0.46)
    m = fork(c, 0.46, [m, y[4]], [0.46, e], stem=0.2)
    g = fork(c, 1.0, [y[5], y[6]], e, stem=0.6)
    g = fork(c, 0.6, [g, y[7]], [0.6, e], stem=0.2)
    fork(c, 0.2, [m, g], 0.2, stem=0.06)
    c.text((0.94, y[0] + 0.03), "\\strut animals", pos="left", gap=0, color="accent")
    for k, (name, signs) in enumerate(ROWS):
        c.text((e + 0.07, y[k]), "\\strut " + name, pos="right", gap=0)
        for x, s in zip(COLS, signs):
            mark(c, x, y[k], s)
        if k:
            c.segment((2.8, (y[k] + y[k - 1]) / 2), (W - 0.02, (y[k] + y[k - 1]) / 2), color="light", width=0.6)
    for x, words in zip(COLS, HEADS):
        lines(c, x, 3.3, words)
