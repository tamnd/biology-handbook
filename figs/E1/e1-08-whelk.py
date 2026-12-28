"""E1, Chapter 8, fig:e1-08-whelk (06-costs-and-predictions.md). Height of one drop times the number of drops until a
large whelk breaks, for ten heights. Data: the drops of Zach 1979, ref zach1979; the mean height that wild crows used,
5.2 m, is from Zach 1978, ref zach1978."""

from _e1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

HEIGHT = (1.5, 2, 3, 4, 5, 6, 7, 8, 10, 15)
DROPS = (56, 20, 10.2, 7.6, 6, 5, 4.3, 3.8, 3.1, 2.5)
CROWS = 5.2
W, H = w(0.9), 2.75


@figure("e1-08-whelk", size=(W, H), aspect="equal",
        alt="Total climb against the height of one drop. The curve falls from 84 metres at 1.5 metres to about 30 metres"
            " between 3 and 10 metres and rises to 37.5 at 15 metres. A dashed line marks 5.2 metres, the mean height"
            " used by crows.")
def whelk(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 16), (0, 100), box=(0.45, 0.5, W - 0.2, 2.3))
    f.axes("", "", xticks=range(0, 17, 2), yticks=range(0, 101, 20), grid=False, over=(0.12, 0.12))
    for v in range(20, 101, 20):
        c.segment(f(0, v), f(16, v), color="light", width=0.5)
    c.text(f(0, 100) + (-0.35, 0.28), "total climb (m)", pos="right")
    c.text((0.5 * (0.45 + W - 0.2), 0.12), "height of one drop (m)")
    climb = [h * n for h, n in zip(HEIGHT, DROPS, strict=True)]
    c.segment(f(CROWS, 0), f(CROWS, 78), color="ink", width=1.0, dash="dashed")
    c.text(f(CROWS, 70), "mean height used by crows", pos="right", gap=4)
    c.path(f.pts(HEIGHT, climb), color="accent", width=1.2)
    for p in f.pts(HEIGHT, climb):
        c.point(p, r=2.2, color="accent")
