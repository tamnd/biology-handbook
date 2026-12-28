"""F4, Chapter 8, fig:two-spreads. Single leaves scatter by the same amount at any sample size, while the mean of a

sample scatters less, and less again for a larger sample. Three rows on one scale, centred on the true mean.
"""

import math

from _f4_08 import CODE, MEAN, SD, dot_stack, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three rows over one shared horizontal scale of leaf length, all centred on the true mean. The top row is a"
       " wide scatter of single leaf lengths, labelled single leaves, the spread does not change with sample size."
       " The middle row is a narrower cluster of dots, each dot a mean of ten leaves, labelled means of ten. The"
       " bottom row is a tight cluster, each dot a mean of a hundred leaves, labelled means of a hundred. An arrow"
       " down the side reads the mean settles as the sample grows, while the single leaves scatter the same as ever.")

W, H = w(0.85), 3.05
UNIT, X0 = 0.44, 1.78          # inches for a centimetre of leaf, and the place of the true mean

# the dots of a row scatter by SD, SD over the root of 10 and SD over the root of 100
ROWS = [
    (2.05, "single leaves", 1, 388),
    (1.27, "means of ten", 10, 18),
    (0.49, "means of a hundred", 100, 6),
]


def xof(cm):
    return X0 + UNIT * (cm - MEAN)


@figure("f4-08-two-spreads", size=(W, H), alt=ALT)
def two_spreads(c):
    c.view(0, W, 0, H)
    c.segment((X0, 0.44), (X0, H - 0.24), color="mutedtext", width=0.9, dash="dashed")
    c.text((X0, H - 0.13), "true mean", size="footnotesize", color="mutedtext")
    for y, name, size, seed in ROWS:
        c.segment((0.05, y), (3.45, y), color="mutedtext", width=0.8)
        dot_stack(c, xof, y, SD / math.sqrt(size), 25, seed=seed)
        c.text((0.05, y + (0.6 if size == 1 else 0.3)), name, pos="right", size="footnotesize", gap=0)
    for cm in (3, 4, 5, 6, 7, 8, 9):
        c.segment((xof(cm), 0.49), (xof(cm), 0.44), color="mutedtext", width=0.8)
        c.text((xof(cm), 0.34), str(cm), size="footnotesize", color="mutedtext")
    c.text((X0, 0.14), "leaf length (cm)", size="footnotesize", color="mutedtext")
    for j, line in enumerate(["the same", "spread at any", "sample size"]):
        c.text((3.6, 2.45 - 0.17 * j), line, pos="right", size="footnotesize", gap=0)
    c.path([(3.52, 1.75), (3.52, 0.55)], color="accent", width=1.2, arrow="->")
    for j, line in enumerate(["the mean", "settles as", "the sample", "grows"]):
        c.text((3.6, 1.42 - 0.17 * j), line, pos="right", size="footnotesize", color="accent", gap=0)
