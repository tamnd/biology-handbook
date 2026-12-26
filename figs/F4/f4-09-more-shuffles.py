"""F4, Chapter 9, fig:more-shuffles. When the deals are too many to list, sample them at random. The estimate of the p
value wobbles around the true value, and the wobble shrinks as the square root of the number of shuffles.
"""

from _f4_09 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A plot of the estimated p value against the number of shuffles. The horizontal axis steps through one hundred,"
       " one thousand, ten thousand and one hundred thousand shuffles; the vertical axis is the estimated p value from"
       " zero to one tenth. A dashed level across the middle marks the true value near 0.05. At one hundred shuffles"
       " the estimates scatter widely above and below the level; at each larger count the cluster is tighter, and at"
       " one hundred thousand the points sit almost on the line. More shuffles, less wobble.")

PTRUE = 0.05
VLO, VHI, Y0, Y1 = 0.0, 0.1, 0.5, 3.8
COLS = [(1.2, "100"), (3.0, "1000"), (4.8, "10000"), (6.6, "100000")]
BASE = [0.95, -0.75, 0.45, -1.0, 0.6, -0.35, 0.15, -0.55]
AMP = [0.030, 0.0105, 0.0035, 0.0012]


def ymap(p):
    return Y0 + (Y1 - Y0) * (p - VLO) / (VHI - VLO)


@figure("f4-09-more-shuffles", size=(w(0.85), 2.9), aspect="auto", alt=ALT)
def more_shuffles(c):
    c.axes(0, 7.4, VLO, VHI, xlabel=r"\text{number of shuffles}", ylabel=r"\text{estimated } p",
           xticks=(), yticks=(0.0, 0.05, 0.1), yticklabels=("0", "0.05", "0.10"))
    yt = ymap(PTRUE)
    c.segment((0.4, yt), (7.2, yt), color="muted", width=1.0, dash="dashed")
    c.text((7.15, yt), "true p", pos="right", size="scriptsize", color="mutedtext")
    for (x, label), amp in zip(COLS, AMP):
        for b in BASE:
            c.point((x, ymap(PTRUE + amp * b)), r=1.1, color="accent")
        c.text((x, VLO), label, pos="below", size="scriptsize", color="mutedtext")
