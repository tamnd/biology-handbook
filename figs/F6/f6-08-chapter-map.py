"""F6, Chapter 8, fig:f6-08-chapter-map (index.md). Six stops on a winding path."""

import numpy as np

from _f6_08 import LETTER, bracket, die, rect, row, say, text_sheet, w
from bhb.figlib import figure, tint

W, H = w(1), 3.16
X = [0.50, 1.36, 2.22, 3.08, 3.94, 4.80]
MID, AMP = 1.58, 0.20


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-08-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with six numbered stops and a small picture at each. One, a file, a sheet with letters. Two, counts, a row of bars. Three, the other strand, two rows of letters with arrows in opposite directions. Four, three "
            "at a time, letters under three brackets. Five, open frames, a line with coloured bars. Six, chance, a die.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.06, W - 0.06, 200)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    top, low = 2.96, 0.18
    # 1: the file
    text_sheet(c, 0.22, 2.04, 0.58, 0.74, 5, k=0.9)
    say(c, X[0] + 0.02, top, "a file")
    # 2: the counts as bars
    c.segment((1.02, 0.44), (1.72, 0.44), width=1.0)
    for i, tall in enumerate((0.48, 0.44, 0.50, 0.28, 0.33)):
        rect(c, 1.06 + 0.13 * i, 0.44, 1.15 + 0.13 * i, 0.44 + tall, fill=tint("series3", 0.4), color="ink", width=0.8)
    say(c, X[1], low, "counts")
    # 3: two strands with two directions
    s, left = 0.20, X[2] - 0.40
    row(c, left, 2.50, "ATGC", s)
    row(c, left, 2.27, "TACG", s)
    c.arrow((left, 2.68), (left + 0.80, 2.68), width=1.2)
    c.arrow((left + 0.80, 2.09), (left, 2.09), width=1.2)
    say(c, X[2], top, "the other strand")
    # 4: three brackets above nine boxes
    s, left = 0.115, X[3] - 0.5175
    dna = "ATGGCTTGG"
    for i, letter in enumerate(dna):
        rect(c, left + i * s, 0.54, left + (i + 1) * s, 0.72, fill=tint(LETTER[letter], 0.45), color="ink", width=0.8)
    for k in range(3):
        bracket(c, left + 3 * k * s, left + 3 * (k + 1) * s, 0.77, -0.09, 1.3)
    say(c, X[3], low, "three at a time")
    # 5: open frames on a line
    for y, bars in ((2.60, ((3.62, 3.80), (3.98, 4.24))), (2.38, ((3.70, 4.06),)), (2.16, ((3.84, 3.96), (4.10, 4.26)))):
        c.segment((3.54, y), (4.34, y), width=0.9)
        for a, b in bars:
            rect(c, a, y - 0.055, b, y + 0.055, fill=tint("protein", 0.4), color="ink", width=0.8)
    say(c, X[4], top, "open frames")
    # 6: a die
    die(c, X[5] - 0.05, 0.66, 0.40)
    say(c, X[5], low, "chance")
