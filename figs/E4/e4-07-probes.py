"""E4, Chapter 7, fig:e4-07-probes (01-tracks-before-bodies.md). How a row of curved branches comes to be, after the
description of Treptichnus by Gehling and others 2001 and the tests with living priapulid worms by Kesidis and others
2019. The worm is restored."""

import numpy as np

from _e4_07 import CODE, DARK, MUD, SAND, SEA, curve, lead, ottoia, paint, say, scale_bar, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.85
TOP, BED = 0.74, 0.52           # the sea floor; the plane between the sand and the mud
X = (0.52, 1.10, 1.68)          # where the branches come up
HOLE = tint("water", 0.72)


def branch(x):
    """From the plane of the tunnel up to the floor."""
    return curve([(max(0.0, x - 0.62), 0.24), (x - 0.24, 0.24), (x - 0.06, 0.34), (x + 0.02, 0.56), (x + 0.03, TOP)], 10)


def scene(c, words, holes, worm=None, filled=False, tunnel=None):
    c.view(-0.02, 2.5, -0.13, 1.04)
    c.caption = words
    c.polygon([(0, TOP), (2.46, TOP), (2.46, 1.02), (0, 1.02)], fill=SEA, color=None)
    c.polygon([(0, BED), (2.46, BED), (2.46, TOP), (0, TOP)], fill=SAND, color=None)
    c.polygon([(0, -0.10), (2.46, -0.10), (2.46, BED), (0, BED)], fill=MUD, color=None)
    ways = [branch(x) for x in X[:holes]] + [np.array([(0.0, 0.24), (tunnel or max(0.05, X[holes - 1] - 0.55), 0.24)])]
    for p in ways:
        c.path(p, color="ink", width=9.6)
    if tunnel:
        c.circle((tunnel, 0.24), 0.0789, fill="ink", color=None)
        c.circle((tunnel, 0.24), 0.0674, fill=HOLE, color=None)
    for p in ways:
        c.path(p, color=tint("membrane", 0.55) if filled else HOLE, width=8.2)
    c.segment((0, BED), (2.46, BED), color="muted", width=0.7)
    c.segment((0, TOP), (2.46, TOP), color="ink", width=1.0)
    if worm is not None:
        paint(c, ottoia(worm, 0.105), 0, 0, 1, width=0.6)


@figure("e4-07-probes", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four cuts through the sea floor, with sand above mud. In a a worm in a shallow tunnel pushes its front end up. In b it has drawn back and left an open branch. In c it pushes up a second branch further on. In d the worm is gone, and three curved branches in a row are filled with sand.")
def probes(a, b, c, d):
    p = branch(X[0])
    scene(a, "push up", 1, p[7:-1])
    say(a, 1.52, 0.90, "sea water")
    say(a, 1.52, 0.63, "sand")
    say(a, 1.52, 0.28, "mud")
    scene(b, "draw back", 1, curve([(0.10, 0.24), (0.26, 0.23), (0.44, 0.24), (0.64, 0.23), (0.84, 0.24)], 8), tunnel=0.86)
    scene(c, "push up again", 2, branch(X[1])[7:-1])
    scene(d, "sand fills the holes", 3, filled=True)
    scale_bar(d, 1.98, 0.10, 0.30, "1 cm")
