"""F5, Chapter 11, fig:f5-11-rates (04-the-gates-of-the-spike.md). The levels and the time constants of the three gates:
axon 17 of Hodgkin and Huxley (1952), from their tables, and the formulas as lines."""

from _f5_11 import CODE, H, K, NA, axes, levels, measured, nums, paces, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.5)


@figure("f5-11-rates", size=SIZE,
        alt="Two graphs against the voltage, from 0 to 110 millivolts. Left, the levels: m rises along an S from 0.05 and"
            " n from 0.32, both to nearly 1; h falls from 0.6 to almost 0 at 30. Right, the time constants on a"
            " logarithmic axis: m between 0.13 and 0.6 milliseconds, h from 8 down to 1, n from 5 down to 1. Points lie"
            " near all lines; those for the level of n lie a little above between 10 and 40.")
def rates(c):
    sheet(c, *SIZE)
    vs = [0.5 * i for i in range(221)]
    style = (("m", NA, "solid"), ("h", H, "dotted"), ("n", K, "dashed"))
    boxes = ((0.4, 0.5, 2.25, 2.05), (3.05, 0.5, 4.9, 2.05))
    f = axes(c, (0, 110), (0, 1.05), boxes[0], nums(0, 50, 100), nums(0, 0.5, 1), "held voltage, mV", "level of the gate")
    g = axes(c, (0, 110), (0.1, 10), boxes[1], nums(0, 50, 100), nums(0.1, 1, 10), "held voltage, mV",
             "time constant, ms", log=True)
    for i, (name, col, dash) in enumerate(style):
        c.path([f(v, levels(v)[i]) for v in vs], color=col, width=1.3, dash=dash)
        c.path([g(v, paces(v)[i]) for v in vs], color=col, width=1.3, dash=dash)
        for v, level, tau, doubt in measured(name):
            c.point(f(v, level), color=col, hollow=doubt, r=1.7)
            c.point(g(v, tau), color=col, hollow=doubt, r=1.7)
    c.label(f(16, 0.2), "m", pos="right", color=NA, gap=3)
    c.label(f(3, 0.72), "h", pos="right", color=H, gap=0)
    c.label(f(48, 0.8), "n", pos="below right", color=K, gap=2)
    c.label(g(62, 0.25), "m", pos="above right", color=NA, gap=4)
    c.label(g(9, 8.0), "h", pos="right", color=H, gap=2)
    c.label(g(40, 3.0), "n", pos="above right", color=K, gap=2)
