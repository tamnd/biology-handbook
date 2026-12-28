"""E1, Chapter 7, fig:e1-07-seals. (a) The number of northern elephant seals: 20 to 100 about 1890, 350 in 1922, 225,000
in 2010 (Hoffman et al. 2024). (b) Places in 10,000 at which the two copies of the DNA of an animal differ: old northern
seals 14.2 with a standard deviation of 9.2 (Hoelzel et al. 2024), northern 1.8 and southern 14.9 today (Hoffman et al.
2024)."""

import math

from _e1_07 import CODE, plot, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-07-seals", size=(w(1), 2.95), panels=2, cols=2, aspect="equal",
        alt="Two graphs. Graph a: the number of northern elephant seals against the year, from 1880 to 2010, on an axis"
            " in powers of ten. A vertical bar at about 1890 spans 20 to 100. Points stand at 350 in 1922 and at 225,000"
            " in 2010, and a dashed line joins them. Graph b: bars for the number of places in each 10,000 at which the"
            " two copies of the DNA of an animal differ. Northern, old: 14.2 with a long error bar from 5.0 to 23.4."
            " Northern, today: 1.8. Southern, today: 14.9.")
def seals(a, b):
    for c in (a, b):
        c.view(0, 2.5, 0, 2.5)
    lg = math.log10
    f = plot(a, (1880, 2015), (1, 6), (0.62, 0.42, 2.36, 2.15), (1890, 1930, 1970, 2010), range(1, 7), "year",
             "number of seals", ylabels=["10", "100", r"1{,}000", r"10{,}000", r"100{,}000", r"1{,}000{,}000"])
    a.path([f(1890, lg(45)), f(1922, lg(350)), f(2010, lg(225000))], color="muted", width=0.9, dash="dashed")
    a.segment(f(1890, lg(20)), f(1890, lg(100)), color="accent", width=2.0)
    for v in (20, 100):
        p = f(1890, lg(v))
        a.segment((p[0] - 0.05, p[1]), (p[0] + 0.05, p[1]), color="accent", width=1.2)
    a.point(f(1922, lg(350)), color="accent", r=2.8)
    a.point(f(2010, lg(225000)), color="accent", r=2.8)
    p = f(1890, lg(45))
    words(a, p[0] + 0.1, p[1] - 0.08, "20 to 100", pos="right")
    p = f(1922, lg(350))
    a.label((p[0] + 0.06, p[1] - 0.09), "350", pos="right", size="footnotesize")
    p = f(2010, lg(225000))
    a.label((p[0] - 0.05, p[1] + 0.09), r"225{,}000", pos="left", size="footnotesize")
    a.caption = "the numbers"
    g = plot(b, (0, 3), (0, 25), (0.36, 0.42, 2.42, 2.15), (), range(0, 26, 5), "", "places in 10,000", over=0.08,
             xarrow=False)
    for k, (v, one, two, fill) in enumerate(((14.2, "northern,", "old", tint("ink", 0.8)),
                                             (1.8, "northern,", "today", "accent"),
                                             (14.9, "southern,", "today", tint("ink", 0.8)))):
        x = k + 0.5
        b.polygon([g(x - 0.3, 0), g(x + 0.3, 0), g(x + 0.3, v), g(x - 0.3, v)], fill=fill, color="ink", width=0.7)
        q = g(x, 0)
        words(b, q[0], q[1] - 0.13, one)
        words(b, q[0], q[1] - 0.3, two)
        if k:
            b.label(g(x, v), f"{v}", pos="above", gap=3, size="footnotesize")
    b.segment(g(0.5, 5.0), g(0.5, 23.4), color="ink", width=1.1)
    for v in (5.0, 23.4):
        b.segment(g(0.42, v), g(0.58, v), color="ink", width=1.1)
    b.label(g(0.62, 17), "14.2", pos="right", gap=1, size="footnotesize")
    b.caption = "the variety"
