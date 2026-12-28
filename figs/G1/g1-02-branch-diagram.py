"""G1, Chapter 2, fig:branch-diagram. The branch way to read a dihybrid cross. Seed shape splits three quarters round

to one quarter wrinkled; from each branch the seed colour splits three quarters yellow to one quarter green. Multiply
along each path to reach the four tips: nine sixteenths, three sixteenths, three sixteenths and one sixteenth.
"""

import math  # noqa: F401

from _g1_02 import CODE, seed, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-02-branch-diagram", size=(w(0.9), 3.1), aspect="equal",
        alt="A branch diagram. From a start point two branches split the seed shape: an upper branch marked three"
            " quarters to round and a lower branch marked one quarter to wrinkled. From each of those, two more"
            " branches split the seed colour, each marked three quarters to yellow and one quarter to green. The four"
            " tips, reached by multiplying along each path, read round yellow nine sixteenths, round green three"
            " sixteenths, wrinkled yellow three sixteenths and wrinkled green one sixteenth.")
def branch_diagram(c):
    start = (0.3, 3.0)
    round_n, wrink_n = (2.0, 4.5), (2.0, 1.5)
    # first split: seed shape
    c.path([start, round_n], color="ink")
    c.path([start, wrink_n], color="ink")
    c.text((1.05, 3.95), "3/4", pos="above left", size="footnotesize", color="mutedtext")
    c.text((1.05, 2.05), "1/4", pos="below left", size="footnotesize", color="mutedtext")
    c.text((2.7, 4.5), "round", pos="center", size="footnotesize")
    c.text((2.7, 1.5), "wrinkled", pos="center", size="footnotesize")

    tips = [
        (round_n, (5.2, 5.4), "round", "yellow", "9/16"),
        (round_n, (5.2, 4.0), "round", "green", "3/16"),
        (wrink_n, (5.2, 2.4), "wrinkled", "yellow", "3/16"),
        (wrink_n, (5.2, 1.0), "wrinkled", "green", "1/16"),
    ]
    for node, tip, shape, colour, frac in tips:
        c.path([(node[0] + 1.4, node[1]), tip], color="ink")
        mid = ((node[0] + 1.4 + tip[0]) / 2, (node[1] + tip[1]) / 2)
        above = tip[1] > node[1]
        c.text(mid, "3/4" if colour == "yellow" else "1/4",
               pos="above" if above else "below", size="footnotesize", color="mutedtext")
        seed(c, tip[0] + 0.35, tip[1], kind=shape, r=0.16)
        c.text((tip[0] + 0.7, tip[1]), f"{shape} {colour}   {frac}", pos="right", size="footnotesize")
