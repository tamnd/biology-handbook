"""E1, Chapter 2, fig:e1-02-summary. The chapter in four pictures: the argument, the limit, one round, the gap."""

import math

from _e1_02 import CODE, box, frame, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-02-summary", size=(w(1), 3.55), panels=4, cols=2, aspect="auto",
        alt="A summary in four parts. Part a, the argument: three boxes, they differ, it is inherited, it changes the"
            " number of young, with arrows to a red box, the shares change. Part b, the limit: a curve that rises ever"
            " faster and meets a dashed line named limit. Part c, one round: a bar of one half red and one half white"
            " above a bar of two thirds red and one third white. Part d, the gap: two curves of the spread against"
            " generations, one named units that stays level and one named blending that halves at each step.")
def summary(a, b, c, d):
    a.view(0, 7.8, 0, 4.6)
    for y, t in ((3.95, "they differ"), (2.35, "it is inherited"), (0.75, "it changes the young")):
        box(a, 2.15, y, 4.2, 0.95, [t], 0.5, color="ink")
        a.arrow((4.35, y), (5.25, 2.35 + 0.3 * (y - 2.35)), color="accent", width=1.3)
    box(a, 6.5, 2.35, 2.35, 1.7, ["the shares", "change"], 0.6, color="accent", fill=tint("accent", 0.85), width=1.3)
    a.caption = "the argument"

    frame(b, 0, 10, 0, 10, x="time", y="number", drop=0.13, xticks=[], yticks=[])
    b.segment((0, 7), (10, 7), color="ink", width=1.0, dash="dashed")
    b.text((1.6, 7.9), "limit", pos="center", size="footnotesize")
    b.path([(k / 10, 0.35 * math.exp(0.42 * k / 10)) for k in range(72)], color="accent", width=1.6)
    b.caption = "why most are lost"

    c.view(0, 7.8, 0, 4.6)
    for y, share, t in ((3.0, 1 / 2, "before"), (1.0, 2 / 3, "after")):
        x0, x1 = 1.9, 7.5
        xm = x0 + share * (x1 - x0)
        c.polygon([(x0, y - 0.45), (xm, y - 0.45), (xm, y + 0.45), (x0, y + 0.45)], fill="accent", width=0.9)
        c.polygon([(xm, y - 0.45), (x1, y - 0.45), (x1, y + 0.45), (xm, y + 0.45)], fill="white", width=0.9)
        c.text((1.6, y), t, pos="left", size="footnotesize")
    c.caption = "one round"

    frame(d, 0, 5.4, 0, 1.25, x="generation", y="variance", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1],
          yticklabels=["0", "0.5", "1"])
    d.path([(k, 1) for k in range(6)], color="accent", width=1.5)
    d.path([(k, 0.5 ** k) for k in range(6)], color="muted", width=1.5)
    for k in range(6):
        d.point((k, 1), color="accent", r=2.4)
        d.point((k, 0.5 ** k), color="muted", r=2.4)
    d.text((4.5, 0.79), "units", pos="center", size="footnotesize", color="accent")
    d.text((3.0, 0.38), "blending", pos="center", size="footnotesize")
    d.caption = "the gap, closed"
