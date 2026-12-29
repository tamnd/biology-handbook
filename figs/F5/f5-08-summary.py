"""F5, Chapter 8, fig:f5-08-summary (summary.md). The chapter in four pictures: the late brake, the swing, the loop and
the ring of steps."""

import math

from _f5_08 import CODE, late_logistic, sheet, state, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.05)


@figure("f5-08-summary", size=SIZE, panels=1,
        alt="Four boxes joined by arrows. The first has a state box with a dashed arrow that comes back late with a minus"
            " sign. The second has a wave about a dashed line. The third has two paths that wind to one closed loop. The"
            " fourth has three circles in a ring, joined by arrows.")
def summary(c):
    sheet(c, *SIZE)
    xs = [0.6 + 1.32 * k for k in range(4)]
    for x, title, line in zip(xs, ("a late brake", "a swing", "one loop", "many steps"),
                              ("feedback, delay", "the state swings", "from each start", "make the delay")):
        c.rounded_rect(x - 0.57, 0.06, x + 0.57, 1.88, 0.08, color="ink", width=1.0, fill="white")
        words(c, x, 1.7, title)
        words(c, x, 0.24, line, color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.97), (x + 0.73, 0.97), width=1.0, arrow="->")
    x = xs[0]
    state(c, x, 0.68, "$N$", wide=0.5, high=0.3)
    c.path([(x + 0.27, 0.68), (x + 0.42, 0.72), (x + 0.42, 1.22), (x - 0.42, 1.22), (x - 0.42, 0.72), (x - 0.27, 0.68)],
           width=1.0, dash="dashed", arrow="->")
    words(c, x, 1.36, "late")
    words(c, x - 0.3, 0.86, "$-$")
    x = xs[1]
    ts, ns = late_logistic(1.8, 12)
    c.segment((x - 0.48, 0.87), (x + 0.48, 0.87), color="muted", width=0.6, dash="dashed")
    c.path([(x - 0.48 + 0.96 * t / 12, 0.6 + 0.27 * n) for t, n in zip(ts[::8], ns[::8])], color="accent", width=1.3)
    x, r, y = xs[2], 0.32, 0.97
    c.path([(x + r * math.cos(k * math.pi / 40), y + r * math.sin(k * math.pi / 40)) for k in range(81)], color="accent",
           width=1.6)
    for start, turns in ((0.08, 2.0), (1.42, 1.2)):
        pts = []
        for k in range(int(60 * turns)):
            t = k * math.pi / 30
            a = r / (1 + (1 / start - 1) * math.exp(-0.4 * t))
            pts.append((x + a * math.cos(t + 2.4), y + a * math.sin(t + 2.4)))
        c.path(pts, width=0.7)
    x = xs[3]
    for k in (90, 210, 330):
        c.circle((x + 0.3 * math.cos(math.radians(k)), y + 0.3 * math.sin(math.radians(k))), 0.1, color="ink", width=1.0,
                 fill="white")
        c.path([(x + 0.3 * math.cos(math.radians(k - d)), y + 0.3 * math.sin(math.radians(k - d))) for d in range(26, 93, 6)],
               width=0.9, arrow="->")
