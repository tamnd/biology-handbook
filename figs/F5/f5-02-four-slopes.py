"""F5, Chapter 2, fig:f5-02-four-slopes (05-the-slope-at-a-fixed-point.md). A rule near a fixed point, drawn as a straight
line with the slopes 0.5, 1.5, -0.6 and -1.3, with a walk of a few steps on each."""

from _f5_02 import CODE, axes, w, web  # noqa: F401
from bhb.figlib import figure

CASES = [(0.5, -0.88, 5, "slope 0.5"), (1.5, 0.18, 4, "slope 1.5"), (-0.6, -0.85, 7, "slope $-0.6$"),
         (-1.3, 0.24, 5, "slope $-1.3$")]


@figure("f5-02-four-slopes", size=(w(1), 1.85), panels=4, cols=4,
        alt="Four graphs with a dashed diagonal and a line through a fixed point. The walk climbs in with slope 0.5,"
            " climbs out with 1.5, spirals in with minus 0.6 and spirals out with minus 1.3.")
def slopes(cs):
    for c, (m, start, steps, name) in zip(cs, CASES):
        c.view(0, 1.24, 0, 1.5)
        f = axes(c, (-1, 1), (-1, 1), (0.08, 0.24, 1.1, 1.2), [], [], "now", "next", drop=0.12, over=0.08)
        c.segment(f(-1, -1), f(1, 1), color="muted", width=0.6, dash="dashed")
        q = min(1, 1 / abs(m))
        c.path([f(-q, -m * q), f(q, m * q)], color="accent", width=1.2)
        c.path([f(*p) for p in web(lambda x, m=m: m * x, start, steps, floor=start)], color="ink", width=0.9, arrow="->")
        c.point(f(start, start), r=1.3)
        c.point(f(0, 0), hollow=abs(m) > 1, r=2.3)
        c.caption = name
