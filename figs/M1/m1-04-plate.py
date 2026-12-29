"""M1, Chapter 4, fig:m1-04-plate (index.md). A chain on a strip of paper, the strip rolled up, and the same coil in a protein."""

import numpy as np

from _m1_04 import View, axis_of, frame, gb1, head, inch, lead, paper, ribbon, say, spin
from bhb.figlib import figure

W, H = 5.29, 2.55


@figure("m1-04-plate", size=(W, H), alt="Three drawings from left to right. Left: a slanting strip of paper with upright creases, and on it a chain of atoms that "
        "climbs to the right. Middle: the same strip folded at each crease in the same direction, so that it has become an upright tube with about two turns. "
        "Right: the course of the chain of a small protein, with one coiled ribbon, coloured, that lies across four flat arrows.")
def plate(c):
    inch(c)
    c.view(0, W, 0, H)
    head(c, 1.05, H - 0.14, "Paper, flat")
    head(c, 2.72, H - 0.14, "Paper, folded")
    head(c, 4.35, H - 0.14, "A protein")
    paper(c, (0.10, 0.62), 0.079, 7, half=2.0)
    paper(c, (2.52, 0.40), 0.118, 9, half=2.0, rolled=1.0, start=-50.0, tilt=12, width=1.8, dot=0.05)
    say(c, 0.72, 0.24, "crease")
    lead(c, (0.72, 0.34), (0.66, 0.61))
    ch, _, kind = gb1()
    ax = axis_of(ch, 23, 36)
    mid = np.mean([ch[i]["CA"] for i in ch], axis=0)
    helix = np.mean([ch[i]["CA"] for i in range(23, 37)], axis=0)
    rot = spin(frame(ax, helix - mid), 0, 38)
    ribbon(View(c, rot, mid, (4.33, 1.22), 0.060), ch, kind, hot=lambda k, n: k == "H")
