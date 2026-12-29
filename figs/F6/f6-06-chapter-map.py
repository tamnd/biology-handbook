"""F6, Chapter 6, fig:f6-06-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_06 import GLASS, balance, cross, glass, maize, moth, rim, say, sheet, tick, w
from bhb.figlib import figure, tint

W, H = w(1), 3.20
X = [0.56, 1.40, 2.24, 3.08, 3.92, 4.76]
MID, AMP = 1.60, 0.18


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-06-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with six numbered stops and a small picture at each. One, a known answer, a balance with a weight. Two, the test first, a young maize plant beside an empty sheet. Three, a table of cases, a card with rows "
            "and ticks. Four, a failed test, a moth under a magnifying glass. Five, a rule for all, three dots joined to a triangle. Six, what is left, a row of letters that ends in small ones.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.10, W - 0.10, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    up, low = 2.98, 0.20
    # 1: the balance with its weight
    balance(c, X[0], 2.10, 0.78, k=0.9)
    say(c, X[0], up, "a known answer")
    # 2: young maize and an empty sheet
    maize(c, X[1] - 0.22, 0.52, 0.66, k=0.8)
    sheet(c, X[1] + 0.10, 0.52, 0.38, 0.50, k=0.9)
    say(c, X[1], low, "the test first")
    # 3: the card with its rows
    x0, y0, wide, tall = X[2] - 0.42, 2.09, 0.84, 0.66
    c.rounded_rect(x0, y0, x0 + wide, y0 + tall, 0.04, fill="white", color="ink", width=1.0)
    c.rounded_rect(x0, y0 + 0.51, x0 + wide, y0 + tall, 0.04, fill=tint("ink", 0.80), color="ink", width=0.8)
    for i in range(3):
        v = y0 + 0.42 - 0.165 * i
        c.segment((x0 + 0.08, v), (x0 + (0.42, 0.36, 0.46)[i], v), color="muted", width=1.5)
        tick(c, x0 + wide - 0.15, v, 0.12, width=1.4) if i != 1 else cross(c, x0 + wide - 0.15, v, 0.095, width=1.5)
        if i:
            c.segment((x0, v + 0.083), (x0 + wide, v + 0.083), color="light", width=0.5)
    say(c, X[2], up, "a table of cases")
    # 4: the moth under the glass
    glass(c, X[3] - 0.10, 0.84, 0.29, -42, k=0.9, fill=GLASS)
    moth(c, X[3] - 0.10, 0.85, 0.46, 12, k=0.8)
    rim(c, X[3] - 0.10, 0.84, 0.29, 0.9)
    say(c, X[3], low, "a failed test")
    # 5: three dots
    p = [(X[4] - 0.34, 2.17), (X[4] - 0.02, 2.67), (X[4] + 0.36, 2.23)]
    for a, b, wd in ((0, 1, 1.1), (1, 2, 1.1), (0, 2, 2.2)):
        c.segment(p[a], p[b], color="ink", width=wd)
    for a, col in zip(p, ("dna", "rna", "plastid"), strict=True):
        c.circle(a, 0.075, fill=tint(col, 0.45), color="ink", width=1.0)
    say(c, X[4], up, "a rule for all")
    # 6: letters that end in small ones
    c.rounded_rect(X[5] - 0.47, 0.66, X[5] + 0.47, 0.96, 0.04, fill=GLASS, color="ink", width=0.8)
    c.text((X[5] - 0.02, 0.805), r"\strut\texttt{ACGCgtgg}")
    say(c, X[5], low, "what is left")
