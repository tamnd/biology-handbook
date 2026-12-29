"""B1, Chapter 11, fig:b1-11-folded-rooms (07-groups-with-odd-walls.md). A closed room, a folded membrane with an open door, and the slice that misses the door."""

import math

import numpy as np

from _b1_11 import curl, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.20
R = 0.66                    # the outer edge
ROOM = tint("membrane", 0.78)


def arc(x, y, r, a0, a1, n=40):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1)


@figure("b1-11-folded-rooms", size=(W, H), aspect="equal",
        alt="Three round cells side by side, each with a tangle of DNA in the middle. Cell a, a closed room: a double ring around the DNA with no gap. Cell b, a fold with a door: the inner membrane runs in from the edge in two long bays around the DNA and stays one line, with open doors between the bays. "
            "Cell c, the next slice of cell b: the way in from the edge and the doors do not show, and the bays look like the closed ring of cell a.")
def folded(c):
    c.view(0, W, 0, H)
    y = 1.12
    for x, tag, words, under in zip((0.86, W / 2, W - 0.86), "abc", ("a closed room", "a fold with a door", "the next slice of b"), ("no door in any slice", "this slice hits the door", "this slice misses it")):
        say(c, x, H - 0.13, f"({tag})~{words}")
        say(c, x, 0.16, under)
        c.circle((x, y), R + 0.05, fill="white", color="ink", width=1.4)
        if tag == "b":
            bays = []
            for s in (-1, 1):
                a = -90 + s * 32
                way = np.vstack([arc(x, y, r, a + s * d, a + s * d, 1) for r, d in ((0.80, 0), (0.62, 0), (0.50, 3), (0.41, 12))] + [arc(x, y, 0.37, a + s * 26, 64 if s > 0 else -244, 40)])
                bays.append(sh.tube(sh.resample(sh.spline(way, 6), 120), 0.10))
            c.polygon(sh.union([oval(x, y, R)], 0.006, 1.5, holes=bays), fill=ROOM, color="membrane", width=1.4)
        else:
            c.circle((x, y), R, fill=ROOM, color="membrane", width=1.4)
            c.circle((x, y), 0.42, fill="white", color="membrane", width=1.4)
            c.circle((x, y), 0.32, fill=ROOM, color="membrane", width=1.4)
        curl(c, x, y, 0.21, 0.21, 2, 9, width=0.9)
