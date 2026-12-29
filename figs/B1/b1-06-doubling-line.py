"""B1, Chapter 6, fig:b1-06-doubling-line (section 1). One made-up culture on a plain axis and on a doubling axis."""

import numpy as np

from _b1_06 import CODE, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.75
T = [0, 20, 40, 60, 80, 100, 120]


@figure("b1-06-doubling-line", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two charts of the same made-up culture, which starts with one cell and doubles every 20 minutes for two hours. Panel a, a plain axis from 0 to 64 "
            "cells: the points 1, 2, 4, 8, 16, 32 and 64 lie on a curve that is almost flat at first and then steep. Panel b, an axis on which each step is a "
            "doubling: the same seven points lie on a straight line. A small staircase under the line shows one step to the right, 20 minutes, and one step up, "
            "twice as many.")
def doubling(a, b):
    box = (0.38, 0.52, 2.30, 2.05)
    for c in (a, b):
        c.view(0, 2.52, 0, 2.34)
        say(c, 2.42, 0.13, "minutes", pos="left")
        say(c, 0.02, 2.24, "cells", pos="right")
    f = ph.Frame(a, (0, 120), (0, 64), box=box)
    f.axes(x="", y="", xticks=[0, 40, 80, 120], yticks=[0, 16, 32, 48, 64], over=0.08)
    f.curve(lambda t: 2 ** (t / 20), 0, 120, color="accent")
    g = ph.Frame(b, (0, 120), (0, 6), box=box)
    g.axes(x="", y="", xticks=[0, 40, 80, 120], yticks=range(7), yticklabels=[str(2**k) for k in range(7)], over=0.08)
    g.curve(lambda t: t / 20, 0, 120, color="accent")
    for t in T:
        a.point(f(t, 2 ** (t / 20)), color="ink", r=2.0)
        b.point(g(t, t / 20), color="ink", r=2.0)
    b.path([g(60, 3), g(80, 3), g(80, 4)], color="ink", width=1.3)
    say(b, g(84, 3)[0], g(0, 2.62)[1], "20 min", pos="center")
    say(b, g(82, 3)[0], g(0, 3.5)[1], "times 2", pos="right")
    a.caption = "each step adds 16 cells"
    b.caption = "each step doubles the cells"
    assert np.isclose(2 ** (120 / 20), 64)
