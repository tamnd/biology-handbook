"""F4, Chapter 16, fig:forking-paths. The garden of forking paths. Four harmless choices, each a fork, give sixteen

ways to analyse one table of data. When the treatment does nothing, chance still lands about one of the sixteen below
the line, and a worker who walks the paths until one passes reports that one false alarm.
"""

from _f4_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A tree branches from a single root on the left, headed your data, into many paths. At the first fork the"
       " branches are labelled mean or median. At the next, keep or drop the outlier. At the next, all animals or"
       " split by sex. At the next, raw value or change from start. The branches multiply to sixteen endpoints on the"
       " right, each a small circle. Fifteen of the circles are open and marked not significant, and one, reached by a"
       " particular set of choices drawn in the accent, is filled, ringed and marked significant. A label beside it"
       " reads the path you would report. A note reads walk enough paths and one crosses the line by chance.")

XS = [1.0, 2.9, 4.8, 6.7, 8.6]
NLEAF = 16
YB, DY = 0.5, 0.36
SIG = 10
SZ = "scriptsize"

FORKS = [
    (XS[0], ["mean or", "median"]),
    (XS[1], ["keep or", "drop the", "outlier"]),
    (XS[2], ["all animals", "or split", "by sex"]),
    (XS[3], ["raw value", "or change", "from start"]),
]


def leaf_y(i):
    return YB + i * DY


def node_y(level, j):
    blk = NLEAF // (2 ** level)
    centre = j * blk + (blk - 1) / 2
    return YB + centre * DY


@figure("f4-16-forking-paths", size=(w(0.9), 3.6), aspect="auto", alt=ALT)
def forking_paths(c):
    for level in range(4):
        for j in range(2 ** level):
            x0, x1 = XS[level], XS[level + 1]
            y0 = node_y(level, j)
            for child in (2 * j, 2 * j + 1):
                c.segment((x0, y0), (x1, node_y(level + 1, child)), color="muted", width=0.7)

    path = [(XS[level], node_y(level, SIG // 2 ** (4 - level))) for level in range(5)]
    c.path(path, color="accent", width=1.3)                                  # the path that gets reported

    for i in range(NLEAF):
        y = leaf_y(i)
        if i == SIG:
            c.circle((XS[4], y), 0.16, color="accent", width=1.0, fill="white")
            c.point((XS[4], y), r=2.2, color="accent")
        else:
            c.circle((XS[4], y), 0.08, width=0.9, fill="white")

    c.point((XS[0], node_y(0, 0)), r=2.2, color="ink")
    c.text((XS[0] - 0.15, node_y(0, 0) + 0.22), "your", pos="left", size=SZ)
    c.text((XS[0] - 0.15, node_y(0, 0) - 0.22), "data", pos="left", size=SZ)

    for x, lines in FORKS:
        for k, line in enumerate(lines):
            c.text((x, leaf_y(NLEAF - 1) + 1.75 - 0.45 * k), line, pos="center", size=SZ, color="mutedtext")

    c.text((XS[4] + 0.25, leaf_y(SIG)), "significant:", pos="right", size=SZ, color="accent")
    c.text((XS[4] + 0.25, leaf_y(SIG) - 0.45), "the path you", pos="right", size=SZ)
    c.text((XS[4] + 0.25, leaf_y(SIG) - 0.9), "would report", pos="right", size=SZ)
    c.text((XS[4] + 0.25, leaf_y(NLEAF - 1)), "not significant", pos="right", size=SZ, color="mutedtext")

    c.text((5.4, leaf_y(0) - 0.6), "walk enough paths and one crosses the line by chance",
           pos="center", size=SZ, color="mutedtext")
