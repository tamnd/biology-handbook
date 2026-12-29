"""F5, Chapter 3, fig:f5-03-summary. Pure loss, and making with loss: boxes, arrows and curves with one halving time."""

import math

from _f5_03 import CODE, Plot, flow_box, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two box diagrams with a graph under each. Left: a box with one arrow out marked g x, and a curve that falls"
       " toward zero, with marks at a half and a quarter after equal times. Right: a box with an arrow in marked k and an"
       " arrow out marked g x, and a curve that rises toward a dashed line marked k over g, with marks at a half and three"
       " quarters after the same times.")
END = 4.6                                      # halving times on the axis


@figure("f5-03-summary", size=(w(1), 3.1), panels=2, cols=2, alt=ALT)
def summary(a, b):
    for c, made in ((a, False), (b, True)):
        c.view(0, 2.52, 0, 2.7)
        flow_box(c, 0.88, 2.24, 1.62, 2.56)
        c.label((1.25, 2.4), "x", pos="center")
        c.arrow((1.64, 2.4), (2.3, 2.4), width=1.4)
        c.label((1.97, 2.42), "g\\,x", pos="above")
        if made:
            c.arrow((0.2, 2.4), (0.86, 2.4), width=1.4)
            c.label((0.53, 2.42), "k", pos="above")
        p = Plot(c, (0.38, 2.3, 0.42, 1.76), (0, END), (0, 1.12))
        p.frame()
        c.text((1.34, 0.12), "\\strut time")
        c.label((0.3, 1.94), "x", pos="center")

        def f(t):
            return 1 - 2 ** -t if made else 2 ** -t

        p.draw(f, 0, END, color="accent", width=1.6)
        if made:
            p.level(1.0)
            c.label((p.at(0, 1)[0], p.at(0, 1)[1]), "k/g", pos="left")
        else:
            c.label(p.at(0, 1), "x_0", pos="left")
        for t in (1, 2):
            x, y = p.at(t, f(t))
            c.path([(x, p.at(t, 0)[1]), (x, y)], color="muted", width=0.5, dash="dotted")
            c.point((x, y), color="accent", r=2.2)
            c.label(p.at(t, 0), "t_{1/2}" if t == 1 else "2\\,t_{1/2}", pos="below")
            word = {(1, False): "1/2", (2, False): "1/4", (1, True): "1/2", (2, True): "3/4"}[t, made]
            c.label((x, y), word, pos="below right" if made else "above right")
        assert math.isclose(f(1), 0.5)
    a.caption = "only loss"
    b.caption = "making and loss"
