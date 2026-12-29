"""A2, Chapter 13, fig:a2-13-peristalsis-strip (section 7), the four steps of mech:a2-13-push. A tube cut along its length with a lump and the nerve cells of its wall. Not to scale."""

import numpy as np

from _a2_13 import GUT, LINING, MEAT, NERVE, nervecell, oval, w
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:a2-13-push

W, H = 2.55, 1.5
Y = 0.74
WALL = 0.20


def half(x, where, narrow=None, wide=None):
    """Half the inner width of the tube at x: stretched round the lump, narrow and wide at two places."""
    r = 0.21 + 0.16 * np.exp(-((x - where) / 0.30) ** 2)
    if narrow is not None:
        r = r - 0.19 * np.exp(-((x - narrow) / 0.22) ** 2)
    if wide is not None:
        r = r + 0.15 * np.exp(-((x - wide) / 0.32) ** 2)
    return r


def tube(c, where, narrow=None, wide=None, lit=()):
    c.view(0, W, 0, H)
    x = np.linspace(0.04, W - 0.04, 140)
    r = half(x, where, narrow, wide)
    c.polygon(np.vstack([np.stack([x, Y + r], 1), np.stack([x, Y - r], 1)[::-1]]), fill=LINING, color=None)
    for s in (-1, 1):
        inn = np.stack([x, Y + s * r], 1)
        out = np.stack([x, Y + s * (r + WALL)], 1)
        c.polygon(np.vstack([inn, out[::-1]]), fill=GUT, color=None)
        c.path(inn, color="ink", width=1.1)
        c.path(out, color="ink", width=1.1)
        mid = np.stack([x, Y + s * (r + WALL / 2)], 1)
        c.path(mid, color=NERVE, width=1.0)
        for k, q in enumerate(np.linspace(0.16, W - 0.16, 13)):
            nervecell(c, q, Y + s * (half(q, where, narrow, wide) + WALL / 2), r=0.036, lit=k in lit)
    c.polygon(oval(where, Y, 0.31, 0.27 if narrow is None else 0.25), fill=MEAT, color="ink", width=1.0)


@figure("a2-13-peristalsis-strip", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="A strip of four panels, each a gut tube cut along its length with a lump of food and a thin net of nerve cells in the wall. Panel a: the lump stretches "
            "the wall, and nerve cells beside it light up. Panel b: arrows run along the net to the left and to the right. Panel c: the tube is narrow at the left "
            "of the lump and wide at the right. Panel d: the lump has moved to the right, and the wall there is stretched.")
def strip(a, b, d, e):
    x = 1.02
    tube(a, x, lit=(4, 5))
    a.caption = "stretch"
    tube(b, x, lit=(2, 3, 4, 5, 6, 7))
    for y in (Y + 0.70, Y - 0.70):
        b.arrow((x - 0.22, y), (x - 0.86, y), width=1.5, color="accent")
        b.arrow((x + 0.22, y), (x + 0.86, y), width=1.5, color="accent")
    b.caption = "both ways"
    tube(d, x, narrow=x - 0.46, wide=x + 0.52, lit=(2, 7))
    d.arrow((x + 0.38, Y), (x + 0.86, Y), width=1.6)
    d.caption = "narrow and wide"
    tube(e, x + 0.62, lit=(7, 8))
    e.caption = "one step on"
