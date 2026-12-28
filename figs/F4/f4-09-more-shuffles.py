"""F4, Chapter 9, fig:more-shuffles. When the deals are too many to list, sample them at random. The estimate of the p
value wobbles around the true value, and the wobble shrinks as the square root of the number of shuffles. The dots are a
simulation of the test of this chapter: one deal in twenty reaches the result, so the true one-sided p value is 0.05.
"""

import numpy as np
from _f4_09 import CODE, NULL, frame, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A plot of the estimated p value against the number of shuffles. The horizontal axis steps through one hundred,"
       " one thousand, ten thousand and one hundred thousand shuffles, each step ten times the last; the vertical axis is"
       " the estimated p value from zero to one tenth. A dashed level across the middle marks the true value, 0.05. At"
       " one hundred shuffles eight estimates scatter widely above and below the level; at each larger count the cluster"
       " is tighter, and at one hundred thousand the points sit almost on the line. A shaded band around the line"
       " narrows from left to right.")

PTRUE = sum(n for v, n in NULL if v >= 9) / sum(n for _, n in NULL)      # one deal in twenty
RUNS = 8


def error(shuffles):
    """The standard error of the estimate of p from this number of shuffles."""
    return np.sqrt(PTRUE * (1 - PTRUE) / shuffles)


@figure("f4-09-more-shuffles", size=(w(0.85), 2.9), aspect="auto", alt=ALT)
def more_shuffles(c):
    rng = np.random.default_rng(12)                # a fixed seed: the picture is the same each time
    frame(c, (1.6, 5.4), (0, 0.1), xname=r"\text{number of shuffles}", yname=r"\text{estimated } p",
          xticks=(2, 3, 4, 5), xticklabels=("100", "1000", r"10\,000", r"100\,000"), yticks=(0, 0.05, 0.1))
    t = np.linspace(1.88, 5.12, 80)                     # the logarithm of the number of shuffles
    half = 2 * error(10 ** t)
    c.region(np.concatenate([np.c_[t, PTRUE + half], np.c_[t, PTRUE - half][::-1]]), color="muted", k=0.82)
    c.segment((1.6, PTRUE), (5.4, PTRUE), color="muted", width=1.0, dash="dashed")
    c.text((5.42, PTRUE), "true p", pos="right", color="mutedtext")
    for k in (2, 3, 4, 5):
        for j, p in enumerate(rng.binomial(10 ** k, PTRUE, size=RUNS) / 10 ** k):
            c.point((k + 0.02 * (j - (RUNS - 1) / 2), p), r=1.5, color="accent")
