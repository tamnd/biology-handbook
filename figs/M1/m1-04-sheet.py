"""M1, Chapter 4, fig:m1-04-sheet (section 4). Two pairs of strands of the B1 domain of protein G from above, and one strand from its edge."""

import numpy as np

from _m1_04 import View, frame, gb1, hbond, head, inch, say, sticks
from bhb.figlib import figure

W, H = 5.29, 3.5
BONDS = ([(3, 18), (18, 3), (5, 16), (16, 5), (7, 14), (14, 7)], [(52, 4), (6, 52), (54, 6), (8, 54)])


@figure("m1-04-sheet", size=(W, H), alt="Three drawings. Above left: two neighbour strands that run in opposite directions, with six dashed hydrogen bonds between them. "
        "Above right: two neighbour strands that run in the same direction, with four dashed hydrogen bonds that lean to and fro. Grey arrows show the directions. Below: one strand seen from its edge, a zigzag with "
        "side chains that point up and down in turn.")
def sheet(c):
    inch(c)
    c.view(0, W, 0, H)
    ch, _, _ = gb1()

    def pair(a, b, at, s, bonds, title):
        ca = np.array([ch[i]["CA"] for i in (*a, *b)])
        x = ch[a[-1]]["CA"] - ch[a[0]]["CA"]
        y = np.mean([ch[i]["CA"] for i in a], axis=0) - np.mean([ch[i]["CA"] for i in b], axis=0)
        v = View(c, frame(x, y), ca.mean(axis=0), at, s)
        sticks(v, ch, a, side=False, dot=0.05, width=1.7)
        sticks(v, ch, b, side=False, dot=0.05, width=1.7)
        for d, o in bonds:
            hbond(v, ch, d, o, width=1.6)
        head(c, at[0], H - 0.14, title)
        c.arrow((at[0] - 0.45, at[1] + 0.64), (at[0] + 0.45, at[1] + 0.64), color="muted", width=1.6)
        d = 0.45 if title == "Parallel" else -0.45
        c.arrow((at[0] - d, at[1] - 0.64), (at[0] + d, at[1] - 0.64), color="muted", width=1.6)

    pair(range(2, 9), range(13, 20), (1.30, 2.44), 0.106, BONDS[0], "Antiparallel")
    pair(range(3, 10), range(51, 57), (3.98, 2.44), 0.106, BONDS[1], "Parallel")
    ids = range(2, 9)
    ca = np.array([ch[i]["CA"] for i in ids])
    up = sum((-1) ** i * (ch[i]["CB"] - ch[i]["CA"]) for i in ids)
    z = View(c, frame(ca[-1] - ca[0], up), ca.mean(axis=0), (2.65, 0.78), 0.145)
    sticks(z, ch, ids, dot=0.055, width=1.9)
    say(c, 2.65, 0.10, "one strand from its edge")
