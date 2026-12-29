"""F6, Chapter 15, fig:f6-15-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_15 import HUE, KINDS, PALE, code, mark, rect, say, sheet, w
from bhb.figlib import figure, tint

W, H = w(1), 3.05
X = [0.50 + 0.858 * i for i in range(6)]
MID, AMP = 1.52, 0.16


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-15-chapter-map", size=(W, H), aspect="equal",
        alt="A path with six numbered stops and a small picture at each. One, vectors, three boxes in a row. Two, a pipe, "
            "three small tables of falling height with arrows between them. Three, the tilde, large. Four, one line or "
            "three, three lines of different colours. Five, layers, three sheets one over another. Six, three languages, "
            "three pages with the words Go, Py and R.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.06, W - 0.06, 200)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    top, low = 2.88, 0.18
    # 1: three boxes
    for i in range(3):
        rect(c, X[0] - 0.36 + 0.24 * i, 2.22, X[0] - 0.12 + 0.24 * i, 2.46, fill=PALE)
        code(c, X[0] - 0.24 + 0.24 * i, 2.34, str(i + 1))
    say(c, X[0], top, "vectors")
    # 2: tables that shrink
    for i, n in enumerate((5, 4, 2)):
        a = X[1] - 0.38 + 0.29 * i
        for j in range(n):
            rect(c, a, 0.98 - 0.11 * j, a + 0.17, 1.09 - 0.11 * j, fill=PALE, width=0.7)
        if i < 2:
            c.arrow((a + 0.18, 0.92), (a + 0.28, 0.92), width=0.9)
    say(c, X[1], low, "a pipe")
    # 3: the tilde
    c.text((X[2], 2.32), r"\fontsize{34}{34}\selectfont$\boldsymbol{\sim}$", pos="center", color="ink")
    say(c, X[2], top, "the tilde")
    # 4: three lines
    a, b = X[3] - 0.34, 0.44
    c.segment((a, b), (a + 0.70, b), color="ink", width=0.9)
    c.segment((a, b), (a, 1.12), color="ink", width=0.9)
    for kind, p, q in zip(KINDS, ((0.06, 0.12), (0.14, 0.09), (0.34, 0.26)), ((0.36, 0.30), (0.42, 0.27), (0.64, 0.62)), strict=True):
        c.segment((a + p[0], b + p[1]), (a + q[0], b + q[1]), color=HUE[kind], width=1.6)
    say(c, X[3], low, "one line or three")
    # 5: three sheets one over another
    for i in range(3):
        u, v = X[4] - 0.36 + 0.03 * i, 2.02 + 0.20 * i
        c.polygon([(u, v), (u + 0.50, v), (u + 0.66, v + 0.17), (u + 0.16, v + 0.17)], fill="white", color="ink", width=0.9)
    for i, kind in enumerate(KINDS):
        mark(c, X[4] - 0.10 + 0.14 * i, 2.51, kind, 0.045, width=0.8)
    say(c, X[4], top, "layers")
    # 6: three pages
    for i, name in enumerate(("Go", "Py", "R")):
        sheet(c, X[5] - 0.40 + 0.27 * i, 0.62, 0.25, 0.36, fold=0.07)
        code(c, X[5] - 0.275 + 0.27 * i, 0.77, name)
    say(c, X[5], low, "three languages", )
