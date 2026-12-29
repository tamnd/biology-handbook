"""E4, Chapter 13, fig:e4-13-one-jaw (02-reptiles-back-in-the-sea.md). A known ichthyosaur and a restored giant at one scale. Lengths after Lomax and others 2024."""

import numpy as np

from _e4_13 import CLEAR, CODE, SKIN, bar, curve, early_ichthyosaur, lead, person, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.95
M = 0.184                       # inches for one metre


@figure("e4-13-one-jaw", size=(W, H), aspect="equal",
        alt="Two ichthyosaurs at one scale, 5.4 m and about 25 m long, with a person of 1.7 m. Of the large one only a dark piece of the lower jaw was found.")
def jaw(c):
    c.view(0, W, 0, H)
    # the small one
    s = 5.4 * M / 1.04
    x = 1.75
    c.polygon(put(early_ichthyosaur(), x, 2.42, s), fill=SKIN, color="ink", width=0.9)
    c.circle(put([(0.815, 0.018)], x, 2.42, s)[0], 0.018, fill="ink", color=None, n=16)
    say(c, x + 0.5 * s, 2.75, "\\emph{Besanosaurus}, 5.4 m")
    person(c, 3.35, 2.27, 1.7 * M)
    say(c, 3.5, 2.42, "person, 1.7 m", pos="right")
    # the large one
    s = 25 * M / 1.04
    x, y = 0.42, 1.12
    q = lambda pts: put(pts, x, y, s)  # noqa: E731
    c.polygon(q(early_ichthyosaur()), fill=CLEAR, color="ink", width=0.9, dash="dashed")
    c.circle(q([(0.815, 0.02)])[0], 0.05, fill="white", color="ink", width=0.7, n=24, dash="dashed")
    c.path(q(curve([(0.99, -0.002), (0.9, -0.004), (0.83, -0.014)])), color="ink", width=0.7, dash="dashed")
    piece = q(curve([(0.8, -0.03), (0.81, -0.016), (0.845, -0.012), (0.89, -0.01), (0.89, -0.017), (0.85, -0.026), (0.815, -0.036)], closed=True))
    c.polygon(np.array(piece), fill="accent", color="ink", width=0.8)
    say(c, 1.4, 1.72, "\\emph{Ichthyotitan}, about 25 m", pos="center")
    say(c, 3.55, 0.3, "the piece that was found", pos="right")
    lead(c, q([(0.845, -0.03)])[0], (4.3, 0.42))
    bar(c, 0.35, 0.3, 5 * M, "5 m")
