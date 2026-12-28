"""F2, Chapter 8, fig:limiting. The balloon test: with the baking soda fixed, more vinegar makes more gas until the
baking soda runs out, then the balloon stops growing."""

import numpy as np

from _f2_08 import CODE, w
from bhb.figlib import figure, tint


def bottle(c, x, balloon, liquid, soda=False):
    """A bottle on the floor y = 0, in inches, with vinegar in it and a balloon of the radius `balloon` on its neck."""
    c.polygon([(x - 0.21, 0.02), (x + 0.21, 0.02), (x + 0.21, liquid), (x - 0.21, liquid)], color=None,
              fill=tint("water", 0.6))
    if soda:
        heap = [(x + 0.17 * np.cos(t), 0.015 + 0.1 * np.sin(t)) for t in np.linspace(0, np.pi, 40)]
        c.polygon(heap, fill="white", width=0.8)
    c.path([(x - 0.07, 0.88), (x - 0.07, 0.74), (x - 0.21, 0.6), (x - 0.21, 0), (x + 0.21, 0), (x + 0.21, 0.6),
            (x + 0.07, 0.74), (x + 0.07, 0.88)], width=1.1)
    c.polygon([(x - 0.075, 0.8), (x + 0.075, 0.8), (x + 0.05, 0.95), (x - 0.05, 0.95)], width=0.9,
              fill=tint("signal", 0.5))
    c.circle((x, 0.9 + balloon), balloon, width=1.0, fill=tint("signal", 0.5))


@figure("f2-08-limiting", size=(w(0.9), 2.3),
        alt="Three bottles in a row, each with a fixed scoop of baking soda and a balloon over the neck. The first"
            " bottle gets a little vinegar and the balloon is small, with leftover baking soda drawn at the bottom."
            " The second gets more vinegar and the balloon is medium. The third gets a lot of vinegar and the balloon"
            " is large, with leftover vinegar drawn as liquid. To the right, a graph of balloon size against the"
            " amount of vinegar rises as a straight line and then flattens; the bend is marked the point where the"
            " baking soda runs out.")
def limiting(c):
    for x, balloon, liquid, words in ((0, 0.15, 0.17, "a little"), (0.68, 0.25, 0.28, "more"),
                                      (1.45, 0.36, 0.5, "a lot")):
        bottle(c, x, balloon, liquid, soda=x == 0)
        c.text((x, -0.24), words, pos="above", gap=0)
    c.text((0.72, -0.3), "vinegar added", pos="below")
    # the graph on the right
    c.arrow((2.35, 0), (4.4, 0), width=0.9)
    c.arrow((2.35, 0), (2.35, 1.72), width=0.9)
    c.text((3.4, -0.06), "vinegar", pos="below")
    c.text((2.35, 1.75), "balloon size", pos="above")
    bend = (3.3, 1.2)
    c.helper(bend, (bend[0], 0))
    c.curve([(2.35, 0), bend, (4.25, 1.2)], width=1.4)
    c.point(bend, r=1.8)
    c.text((3.6, 1.26), "baking soda runs out", pos="above")
