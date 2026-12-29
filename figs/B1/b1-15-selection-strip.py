"""B1, Chapter 15, fig:b1-15-selection-strip (section 4). Selection as four dishes and as a model with made-up numbers."""

import numpy as np

from _b1_15 import crowd, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.1


@figure("b1-15-selection-strip", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two panels. Panel a: four round dishes, numbered in turn. The first has many pale dots and two dark ones. In the second, with the medicine, most of the pale dots "
            "are gone. In the third only the two dark dots are left. The fourth is full of dark dots. Panel b: number of cells on a scale of powers of ten against hours "
            "from 0 to 12. A straight line for the sensitive cells falls from ten to the ninth to one at 9 hours. A line for the resistant cells rises slowly from 10. Their "
            "sum falls to a lowest point of about 1,200 at 6.5 hours and then rises.")
def selection(a, b):
    a.view(0, 2.55, 0, 2.70)
    r = 0.50
    at = [(0.62, 2.10), (1.92, 2.10), (1.92, 0.80), (0.62, 0.80)]
    crowd(a, *at[0], r, 40, 2, 21)
    crowd(a, *at[1], r, 9, 2, 21)
    crowd(a, *at[2], r, 0, 2, 21)
    crowd(a, *at[3], r, 0, 42, 21)
    a.arrow((1.17, 2.10), (1.37, 2.10), color="ink", width=1.4)
    a.arrow((1.92, 1.55), (1.92, 1.35), color="ink", width=1.4)
    a.arrow((1.37, 0.80), (1.17, 0.80), color="ink", width=1.4)
    for (x, y), n in zip(at, ("1", "2", "3", "4"), strict=True):
        say(a, x - 0.52, y + 0.42, n)
    b.view(0, 2.55, 0, 2.70)
    f = ph.Frame(b, (0, 12), (0, 9), box=(0.44, 0.52, 2.38, 2.34))
    f.axes(x="", y="", xticks=range(0, 13, 3), yticks=[0, 3, 6, 9], yticklabels=["$1$", "$10^3$", "$10^6$", "$10^9$"], over=0.08)
    t = np.linspace(0, 12, 241)
    s, q = 9 - t, 1 + t * np.log10(2)
    b.path(f.pts(t, np.log10(10.0 ** s + 10.0 ** q)), color="light", width=6.0)
    b.path(f.pts(t[t <= 9], s[t <= 9]), color="muted", width=1.5, dash="dashed")
    b.path(f.pts(t, q), color="ink", width=1.5)
    say(b, 0.02, 2.58, "cells", pos="right")
    say(b, 2.46, 0.13, "hours", pos="left")
    say(b, *f(3.4, 6.5), "sensitive", pos="right")
    say(b, *f(8.1, 2.55), "resistant", pos="right")
    a.caption = "one crowd, four times"
    b.caption = "the numbers"
