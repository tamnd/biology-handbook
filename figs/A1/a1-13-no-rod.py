"""A1, Chapter 13, fig:a1-13-no-rod (section 5). Sea squirt larvae with and without a good copy of the gene Brachyury."""

import numpy as np

from _a1_13 import INNER, PALE, ROD, head, larva, lead, oval, put, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.0
S = 3.5


@figure("a1-13-no-rod", size=(W, H), aspect="equal",
        alt="Two sea squirt larvae below each other. Top, one good copy at least: a trunk and a long tail with a row of coin-like cells below a hollow "
            "cord. Bottom, two broken copies: the same trunk and a short stump of a tail. In the stump lies a heap of cells without a row. Some of the "
            "cells in the heap are drawn in the colour and with the double edge of the gut, and a line leads to the words cells with marks of the gut.")
def two(c):
    c.view(0, W, 0, H)
    x = 0.10 + 0.51 * S
    head(c, 0.04, H - 0.13, "one good copy at least", pos="right")
    q = larva(c, x, 2.30, S, slits=False)
    say(c, 3.70, 2.66, "rod: cells in a row", pos="right")
    lead(c, (3.67, 2.64), q([(0.16, 0.005)])[0])
    head(c, 0.04, 1.62, "both copies broken", pos="right")
    y = 0.95
    q = put(x, y, S)
    stump = sh.spline([(-0.27, 0.075), (-0.14, 0.066), (-0.02, 0.050), (0.02, 0.0), (-0.02, -0.050), (-0.14, -0.066), (-0.27, -0.075)], 8)
    c.polygon(q(stump), fill=PALE, color="ink", width=0.9)
    larva(c, x, y, S, slits=False, tail=False)
    heap = [(-0.200, 0.030), (-0.165, 0.038), (-0.130, 0.030), (-0.095, 0.034), (-0.215, -0.002), (-0.180, 0.004), (-0.146, -0.002), (-0.110, 0.001), (-0.075, 0.006), (-0.042, 0.010), (-0.195, -0.034), (-0.160, -0.034), (-0.125, -0.033), (-0.090, -0.028), (-0.054, -0.022), (-0.060, 0.034)]
    gut = {3, 7, 13, 9}
    for k, uv in enumerate(heap):
        p = q([uv])[0]
        if k in gut:
            c.polygon(oval(*p, 0.056, 0.052), fill=INNER, color="ink", width=0.7)
            c.path(oval(*p, 0.036, 0.032), color="ink", width=0.6)
        else:
            c.polygon(oval(*p, 0.056, 0.052), fill=ROD, color="ink", width=0.7)
    say(c, 2.55, 1.32, "a heap, no row", pos="right")
    lead(c, (2.52, 1.30), q([(-0.140, 0.038)])[0])
    say(c, 2.55, 0.72, "cells with marks of the gut", pos="right")
    lead(c, (2.52, 0.74), q([(-0.082, -0.028)])[0])
    say(c, 0.55, 0.30, "trunk")
    lead(c, (0.55, 0.40), (0.55, 0.68))
