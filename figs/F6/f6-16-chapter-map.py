"""F6, Chapter 16, fig:f6-16-chapter-map (index.md). Seven stops on a winding path."""

import numpy as np

from _f6_16 import GLASS, bars, commit, bend, folder, lock, say, screen, sheet, sparrow, tick, w
from bhb.figlib import figure, tint

W, H = w(1), 2.94
X = [0.46 + 0.728 * i for i in range(7)]
MID, AMP = 1.56, 0.17


def path(x):
    return MID + AMP * np.cos(np.pi * (x - X[0]) / (X[1] - X[0]))


@figure("f6-16-chapter-map", size=(W, H), aspect="equal",
        alt="A path with seven numbered stops: a folder with a question mark, a row of versions with a side branch, "
            "a crossed version with an arrow back, a lock, a sheet with a seal, a computer that shows a program, and "
            "a sparrow beside a picture of bars.")
def chapter_map(c):
    c.view(0, W, 0.17, 0.17 + H)
    x = np.linspace(0.06, W - 0.06, 200)
    way = np.stack([x, path(x)], axis=1)
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    for i, v in enumerate(X):
        c.circle((v, path(v)), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, path(v), r"\textbf{" + str(i + 1) + "}")
    top, low = 2.92, 0.34
    folder(c, X[0] - 0.30, 2.12, 0.60, 0.50)
    say(c, X[0], 2.34, r"\textbf{?}")
    say(c, X[0], top, "a stranger")
    # 2: versions
    for a, b in (((X[1] - 0.24, 0.72), (X[1] + 0.24, 0.72)), ((X[1], 0.72), (X[1] + 0.24, 1.00))):
        c.segment(a, b, color="ink", width=1.4)
    for a, b in ((X[1] - 0.24, 0.72), (X[1], 0.72), (X[1] + 0.24, 0.72), (X[1] + 0.24, 1.00)):
        commit(c, a, b, 0.08)
    say(c, X[1], low, "versions")
    # 3: the mistake
    c.segment((X[2] - 0.24, 2.18), (X[2] + 0.24, 2.18), color="ink", width=1.4)
    commit(c, X[2] - 0.24, 2.18, 0.08)
    commit(c, X[2], 2.18, 0.10, "bad")
    commit(c, X[2] + 0.24, 2.18, 0.08)
    c.path(bend((X[2] + 0.22, 2.31), (X[2] - 0.22, 2.31), 0.24), color="accent", width=1.6, arrow="->")
    say(c, X[2], top, "the repair")
    lock(c, X[3] - 0.20, 0.62, 0.40)
    say(c, X[3], low, "fixed")
    # 5: a sheet with a seal
    sheet(c, X[4] - 0.23, 2.06, 0.46, 0.62, lines=3)
    c.circle((X[4] + 0.12, 2.17), 0.095, n=30, fill=tint("accent", 0.55), color="ink", width=0.8)
    say(c, X[4], top, "a licence")
    a, b, l, h = screen(c, X[5], 0.52, 0.66)
    for i, long in enumerate((0.30, 0.38, 0.24)):
        c.segment((a + 0.06, h - 0.09 - 0.10 * i), (a + 0.06 + long, h - 0.09 - 0.10 * i), color="muted", width=1.3)
    say(c, X[5], low, "a machine")
    sparrow(c, X[6] - 0.06, 2.50 - 0.42, 0.46, k=0.7, fine=False)
    say(c, X[6], top, "your own")
