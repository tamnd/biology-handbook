"""A1, Chapter 13, fig:a1-13-four-parts (section 1). Lancelet, sea squirt larva and fish embryo with the four shared parts."""

import numpy as np

from _a1_13 import ANUS, bracket, fish, lancelet, larva, lead, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
X, S = 3.28, 3.92


@figure("a1-13-four-parts", size=(W, H), aspect="equal",
        alt="Three side views below each other, with the head at the left. Top: a lancelet, pointed at both ends. Middle: a sea squirt larva with an egg-shaped "
            "trunk and a thin tail. Bottom: a fish embryo with a large eye, a ball of yolk and a tail with a fin edge. In each of them the same four parts have the "
            "same signs: a rod with cross lines, a hollow cord drawn as a double line above the rod, slanting slits in the throat, and a bracket below the piece of "
            "tail behind the rear opening of the gut. In the larva the bracket has the same place, but the slits are drawn as dashed ovals because they are not yet open.")
def parts(c):
    c.view(0, W, 0, H)
    y = (2.62, 1.56, 0.56)
    q = lancelet(c, X, y[0], S)
    bracket(c, q([(ANUS + 0.005, -0.085)])[0], q([(0.5, -0.085)])[0])
    top = H - 0.14
    for words, x, u, v in (("slits", 1.85, -0.375 + 0.0265 * 1, -0.018), ("hollow nerve cord", 3.05, -0.10, 0.051), ("rod", 4.32, 0.20, 0.018)):
        say(c, x, top, words)
        lead(c, (x, top - 0.11), np.asarray(q([(u, v)])[0]))
    say(c, q([(0.405, 0)])[0][0], y[0] - 0.53, "tail")
    q = larva(c, X, y[1], S)
    bracket(c, q([(-0.215, -0.075)])[0], q([(0.5, -0.075)])[0])
    q = fish(c, X, y[2], S)
    bracket(c, q([(0.135, -0.085)])[0], q([(0.5, -0.085)])[0])
    for v, a, b in zip(y, ("lancelet", "sea squirt larva", "fish embryo"), ("up to 80 mm", "about 1 mm", "about 3 mm"), strict=True):
        say(c, 0.02, v + 0.09, a, pos="right")
        say(c, 0.02, v - 0.09, b, pos="right")
