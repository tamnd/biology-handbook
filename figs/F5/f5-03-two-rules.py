"""F5, Chapter 3, fig:f5-03-two-rules. A fall by equal shares and a fall by equal amounts, on two kinds of axis. The
numbers are made up and stand in the table of the section."""

import math

from _f5_03 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two graphs of the same made-up numbers against hours. Panel a, ordinary axis: equal amounts is a straight dashed"
       " line from 8 at the start to 0 at 8 hours; equal shares is a solid curve through 8, 4, 2, 1 and 0.5 that"
       " flattens. Panel b, logarithmic axis: equal shares is a straight solid line; equal amounts is a dashed curve"
       " that bends down and falls off the graph near 8 hours.")
SHARES, AMOUNTS = (8, 4, 2, 1, 0.5), (8, 6, 4, 2, 0)
BOX = (0.38, 2.38, 0.42, 1.9)


def shares(t):
    return 8 * 2 ** (-t / 2)


def amounts(t):
    return 8 - t


@figure("f5-03-two-rules", size=(w(1), 2.75), panels=2, cols=2, alt=ALT)
def two_rules(a, b):
    assert [shares(2 * i) for i in range(5)] == list(SHARES) and [amounts(2 * i) for i in range(5)] == list(AMOUNTS)
    low = 0.25
    for c, log, end in ((a, False, 8), (b, True, 8 - low)):
        c.view(0, 2.52, 0, 2.3)
        p = Plot(c, BOX, (0, 8), (low, 8) if log else (0, 8), log=log)
        p.frame((0, 2, 4, 6, 8), (0.25, 0.5, 1, 2, 4, 8) if log else (0, 2, 4, 6, 8), "hours", "units")
        p.draw(shares, 0, 8, color="accent", width=1.4)
        p.draw(amounts, 0, end, dash="dashed", width=1.2)
        for i in range(5):
            c.point(p.at(2 * i, SHARES[i]), color="accent", r=1.7)
            if AMOUNTS[i] or not log:
                c.point(p.at(2 * i, AMOUNTS[i]), r=1.7)
        if log:
            c.text(p.at(4.9, 5.2), "\\strut equal amounts", pos="right", gap=0)
            c.text(p.at(0.5, 1.02), "\\strut equal shares", pos="right", gap=0, color="accent")
        else:
            c.text(p.at(3.3, 5.6), "\\strut equal amounts", pos="right", gap=0)
            c.text(p.at(0.35, 1.0), "\\strut equal shares", pos="right", gap=0, color="accent")
    a.caption = "ordinary axis"
    b.caption = "logarithmic axis"
