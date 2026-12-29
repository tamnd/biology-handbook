"""L1, Chapter 5, fig:l1-05-one-more-egg. (a) A model with made-up numbers: three birds with incomes of 10, 14 and 18
units; an egg costs one unit. (b) Winder et al. 2025: change of the odds that a parent lives to the next year for one egg
more, -0.0522 (-0.1406 to 0.0363) when people add it, 0.0747 (-0.0288 to 0.178) in natural broods, as log odds."""

import math

from _l1_05 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

OWN = [(4, 6), (6, 8), (8, 10)]                   # (eggs, units left for the body)
ODDS = [(2, -0.0522, -0.1406, 0.0363), (1, 0.0747, -0.0288, 0.178)]


def percent(x):
    return 100 * (math.exp(x) - 1)


@figure("l1-05-one-more-egg", size=(w(1), 2.75), panels=2, cols=2, aspect="auto",
        alt="Two panels. Panel a, a model with made-up numbers: three filled dots at 4 eggs and 6 units for the"
            " body, 6 and 8, 8 and 10, rise to the right. From each an arrow goes one egg to the right and one"
            " unit down. Panel b, measured in 30 bird species: the change of the odds that a parent lives. An"
            " added egg: minus 5 percent, interval minus 13 to plus 4. One egg more by nature: plus 8 percent,"
            " interval minus 3 to plus 20.")
def one_more_egg(a, b):
    frame(a, (0, 10), (0, 12), "eggs", "units for the body", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 4, 8, 12))
    for x, y in OWN:
        a.arrow((x + 0.12, y - 0.12), (x + 0.86, y - 0.86), color="accent", width=1.2)
        a.point((x, y), color="ink", r=3.2)
        a.point((x + 1, y - 1), color="accent", r=3.0, hollow=True)
    a.caption = "a model"
    b.path([(0, 0.3), (0, 2.75)], color="muted", width=0.8, dash="dashed")
    b.path([(-17, 0.3), (24, 0.3)], color="ink", width=0.9)
    for t in (-10, 0, 10, 20):
        b.tick((t, 0.3), (0, 1))
        b.label((t, 0.3), ("+" if t > 0 else "") + rf"{t}\%", pos="below", size="footnotesize", gap=2.6, tick=True)
    for (y, m, lo, hi), name in zip(ODDS, ("an added egg", "an egg more by nature")):
        colour = "accent" if y == 2 else "ink"
        b.segment((percent(lo), y), (percent(hi), y), color=colour, width=1.2)
        for q in (lo, hi):
            b.tick((percent(q), y), (0, 1), length=5, color=colour, width=1.2)
        b.point((percent(m), y), color=colour, r=3.2, hollow=y == 2)
        b.text((0.6, y + 0.3), "\\strut " + name, pos="right", gap=2, size="footnotesize")
    b.text((3.5, 0.3), "change of the odds to live", pos="below", gap=16, color="mutedtext")
    b.view(-18, 25, -0.35, 3.1)
    b.caption = "measured"
