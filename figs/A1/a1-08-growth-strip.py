"""A1, Chapter 8, fig:a1-08-growth-strip (section 2). A young bristle worm adds a ring in front of its end piece, in four steps."""

import numpy as np

from _a1_08 import GREY, PALE, SHADE, line, oval, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.55
X = -2.6
D = 0.78
SIZE = {1: 0.225, 2: 0.225, 3: 0.215, 4: 0.20, 5: 0.17}


def animal(c, rings, small=None, band=False):
    """The worm with its head at the left; returns the x of the belt."""
    for m in (1, -1):
        line(c, (X - 0.16, m * 0.05), (X - 0.36, m * 0.09), (X - 0.50, m * 0.20), width=1.1)
        line(c, (X - 0.05, m * 0.12), (X - 0.18, m * 0.22), (X - 0.36, m * 0.27), width=1.1)
    c.polygon(oval(X - 0.02, 0, 0.23, 0.18), fill=SHADE, color="ink", width=0.9)
    for m in (1, -1):
        c.circle((X - 0.06, m * 0.065), 0.025, fill="ink", color=None)
    x = X + 0.18
    for k in range(1, rings + 1):
        h = SIZE[k]
        d = D * (0.62 if k == small else 1)
        for m in (1, -1):
            for u in (-0.06, 0.0, 0.06):
                c.path([(x + d / 2 + u * 0.7, m * h * 0.9), (x + d / 2 + u * 1.6, m * (h + (0.05 if k == small else 0.10)))], color="ink", width=0.8)
        c.rounded_rect(x, -h, x + d, h, 0.06, fill=PALE, color="ink", width=0.9)
        c.text((x + d / 2, 0), str(k))
        x += d
    h = 0.165 if rings < 5 else 0.15
    if band:
        c.rounded_rect(x, -h, x + 0.17, h, 0.03, fill="white", color="ink", width=0.9)
        x += 0.17
    b = 0.17
    c.polygon([(x, -h), (x + b, -h), (x + b, h), (x, h)], fill=SHADE, color="ink", width=0.9)
    for y in np.arange(-h + 0.01, h - 0.05, 0.062):
        c.segment((x, y), (x + b, min(h, y + 0.10)), color="accent", width=1.1)
    c.polygon(np.vstack([[(x + b, -h * 0.9)], oval(x + b + 0.12, 0, 0.15, h * 0.85, n=40)[[*range(30, 40), *range(0, 11)]], [(x + b, h * 0.9)]]), fill=GREY, color="ink", width=0.9)
    return x + b / 2, h


@figure("a1-08-growth-strip", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="A strip of four panels. Each shows a young worm from above, with the head at the left. Panel a: a head, three rings with bristles numbered 1 to "
            "3, a dark hatched belt and a round end piece. Panel b: the same three rings, a new pale band and the hatched belt behind it. Panel c: the band has "
            "become ring 4 with small bristles. Panel d: rings 1 to 5, ring 5 small and newest, then the hatched belt and the end piece.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-3.6, 3.6, -0.31, 0.31)
    x, h = animal(a, 3)
    c = a
    c.path([(x, h + 0.01), (x + 0.12, 0.20), (x + 0.62, 0.20)], color="ink", width=0.6)
    say(c, x + 0.66, 0.20, "growth zone", pos="right")
    a.caption = "three rings and a belt of dividing cells"
    x, h = animal(b, 3, band=True)
    b.path([(x - 0.17, h + 0.01), (x + 0.0, 0.20), (x + 0.62, 0.20)], color="ink", width=0.6)
    say(b, x + 0.66, 0.20, "new band", pos="right")
    b.caption = "new cells stay behind in front of the belt"
    animal(d, 4, small=4)
    d.caption = "the band has become ring 4"
    x, h = animal(e, 5, small=5)
    e.path([(x + 0.36, 0.0), (x + 0.62, 0.0)], color="ink", width=0.6)
    say(e, x + 0.66, 0.0, "end piece", pos="right")
    e.caption = "and the next one is ring 5"
