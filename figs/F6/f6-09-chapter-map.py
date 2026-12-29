"""F6, Chapter 9, fig:f6-09-chapter-map (index.md). Seven stops on a winding path."""

import numpy as np

from _f6_09 import CASE, DOUBT, FAINT, bent, cell, code, cup, machine, phage, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.20
X = [0.46, 1.19, 1.92, 2.645, 3.37, 4.10, 4.83]
MID, AMP = 1.60, 0.20


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-09-chapter-map", size=(W, H), aspect="equal",
        alt="A path from left to right with seven numbered stops and a small picture at each. One, the machine, a case with a screen. Two, four lines, a sheet with four rows. Three, one sign, the sign I and the number 40. Four, add, a cup "
            "that is partly filled. Five, along the read, a rising curve. Six, cut or keep, a bar with a dashed end and scissors marks. Seven, the genome, a virus with a long tail.")
def chapter_map(c):
    c.view(0, W, 0, H)
    x = np.linspace(0.08, W - 0.08, 180)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    up, low = 3.02, 0.18
    machine(c, 0.14, 2.20, 0.64, 0.50, k=0.8)
    say(c, 0.50, up, "the machine")
    # 2: a sheet with four rows
    rect(c, 0.90, 0.42, 1.48, 1.02, width=1.0)
    for k, (r, long) in enumerate(((0.92, 0.30), (0.79, 0.46), (0.66, 0.06), (0.53, 0.46))):
        c.segment((0.96, r), (0.96 + long, r), color="accent" if k == 3 else DARKER, width=2.4)
    say(c, 1.19, low, "four lines")
    # 3: a sign and its score
    cell(c, 1.70, 2.46, 0.24, "I")
    c.arrow((1.86, 2.46), (2.02, 2.46), width=1.0)
    code(c, 2.18, 2.46, "40")
    say(c, 1.92, up, "one sign")
    # 4: the cup
    cup(c, 2.645, 0.42, 0.42, 0.42, 0.6)
    c.arrow((2.645, 1.18), (2.645, 0.94), color="accent", width=1.2)
    say(c, 2.645, low, "add")
    # 5: the curve
    c.path([(3.02, 2.72), (3.02, 2.20), (3.72, 2.20)], color="ink", width=1.0)
    t = np.linspace(0, 1, 40)
    c.path(np.stack([3.06 + 0.62 * t, 2.27 + 0.05 * (1 - t) ** 8 + 0.40 * t ** 3], axis=1), color="accent", width=1.8)
    say(c, 3.37, up, "along the read")
    # 6: a cut
    rect(c, 3.78, 0.62, 4.18, 0.78, fill=tint("dna", 0.80), width=1.0)
    rect(c, 4.18, 0.62, 4.44, 0.78, color="accent", dash="dashed", width=1.0)
    c.segment((4.18, 0.50), (4.18, 0.90), color="accent", width=1.6)
    say(c, 4.10, low, "cut or keep")
    phage(c, 4.83, 2.66, 0.52, k=0.8)
    say(c, 4.83, up, "the genome")


DARKER = CASE
