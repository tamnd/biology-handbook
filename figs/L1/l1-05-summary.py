"""L1, Chapter 5, fig:l1-05-summary. The chapter in four pictures. Drawings, not to scale."""

import math

from _l1_05 import CODE, WATER, bat, guppy, hunter, mouse, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-05-summary", size=(w(1), 2.05), panels=4, cols=4, aspect="equal",
        alt="Four panels. Panel a: a balance with a heap of eggs on the side that goes down and a small bird body"
            " on the other. Panel b: a curve of the young that live against the size of one young, with its top"
            " marked. Panel c: below, a pool with a large hunting fish and a guppy and the word early; above, a"
            " pool with three guppies and the word late. Panel d: a line falls from the word fast to the word"
            " slow, with a mouse and a bat.")
def summary(a, b, c, d):
    for p in (a, b, c, d):
        p.view(-0.1, 6.1, -0.3, 6.0)
    # a balance
    a.polygon([(3, 3.1), (2.45, 0.6), (3.55, 0.6)], fill=tint("ink", 0.7), color="ink", width=0.8)
    a.segment((0.7, 2.5), (5.3, 3.7), color="ink", width=1.6)
    for x, y in ((1.2, 2.63), (4.8, 3.57)):
        a.segment((x - 0.95, y + 0.02), (x + 0.95, y + 0.02), color="ink", width=1.2)
    for x, y in ((0.75, 0), (1.2, 0), (1.65, 0), (0.98, 0.5), (1.42, 0.5)):
        a.spline(oval(x, 2.98 + y, 0.2, 0.28), color="ink", width=0.7, closed=True, fill=tint("accent", 0.35))
    a.spline(oval(4.8, 4.0, 0.42, 0.34), color="ink", width=0.8, closed=True, fill=tint("ink", 0.72))
    say(a, 1.2, 4.55, "eggs")
    say(a, 4.8, 5.1, "body")
    a.caption = "a price"
    # a best size
    b.path([(0.4, 0.7), (0.4, 5.4)], color="ink", width=0.9, arrow="->")
    b.path([(0.4, 0.7), (6.0, 0.7)], color="ink", width=0.9, arrow="->")

    def f(s):
        return 0.6 * (1 - math.exp(-(s - 8) / 13)) / s * 1000 if s > 8 else 0
    pts = [(0.4 + s * 0.13, 0.7 + 0.19 * f(s)) for s in (8 + 0.5 * k for k in range(65))]
    b.path(pts, color="accent", width=1.7)
    top = max(pts, key=lambda q: q[1])
    b.path([(top[0], 0.7), top], color="muted", width=0.9, dash="dotted")
    b.point(top, color="ink", r=2.6)
    say(b, 0.4, 5.55, "alive", pos="right", gap=4)
    say(b, 3.2, 0.7, "size", pos="below", gap=3)
    b.caption = "a best size"
    # who dies
    for x0, x1, y0, y1 in ((0.0, 3.0, 3.2, 5.3), (2.9, 6.0, 0.5, 2.7)):
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=WATER, color="ink", width=0.8)
    guppy(c, 0.95, 4.8, s=0.5)
    guppy(c, 2.1, 4.35, s=0.5, male=False)
    guppy(c, 0.9, 3.7, s=0.5, flip=True)
    guppy(c, 4.5, 2.2, s=0.5)
    hunter(c, 4.45, 1.2, s=1.05, flip=True)
    say(c, 3.2, 4.25, "late", pos="right", gap=2)
    say(c, 2.75, 1.6, "early", pos="left", gap=2)
    c.caption = "above and below"
    # fast to slow
    d.path([(0.5, 4.3), (5.6, 1.5)], color="accent", width=1.7)
    mouse(d, 1.95, 1.75, s=1.1)
    bat(d, 4.4, 4.2, s=1.05)
    say(d, 0.9, 5.4, "fast")
    say(d, 5.2, 0.5, "slow")
    d.caption = "fast to slow"
