"""F5, Chapter 11, fig:f5-11-summary (summary.md). The loop of the voltage and its three kinds of gates, and one spike with
the event that belongs to each part, computed for a push of 15 mV."""

from _f5_11 import CODE, H, K, NA, axes, nums, run, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.85)


def bend(p, m, q, n=24):
    """A bent line from p to q with the control point m."""
    return [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0],
             (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (i / n for i in range(n + 1))]


@figure("f5-11-summary", size=SIZE,
        alt="A box for the voltage V and three boxes: m fast, h slow, n slow. Two dashed arrows join each of them to V. For m"
            " both have a plus. For h the arrow to it has a minus and the arrow back a plus. For n the arrow to it has a"
            " plus and the arrow back a minus. Beside them stands a spike with three marks: m opens, h shuts, n opens.")
def summary(c):
    sheet(c, *SIZE)
    c.rounded_rect(0.05, 1.22, 0.85, 1.6, 0.08, width=1.2, fill=tint("ink", 0.93))
    c.label((0.45, 1.41), "V", pos="center", gap=0)
    rows = ((2.35, "m", "fast", NA, "+"), (1.41, "h", "slow", H, "-"), (0.47, "n", "slow", K, "-"))
    for y, name, pace, col, sign in rows:
        c.rounded_rect(1.75, y - 0.19, 2.65, y + 0.19, 0.08, color=col, width=1.2, fill=tint(col, 0.9))
        c.label((1.95, y), name, pos="center", color=col, gap=0)
        words(c, 2.32, y, pace, color=col)
    dash = {"color": "muted", "width": 0.9, "dash": "dashed", "arrow": "->"}
    c.path(bend((0.72, 1.64), (0.95, 2.1), (1.7, 2.24)), **dash)
    c.path(bend((1.7, 2.46), (0.45, 2.6), (0.36, 1.66)), color=NA, width=1.2, dash="dashed", arrow="->")
    c.path([(0.9, 1.33), (1.7, 1.33)], **dash)
    c.path([(1.7, 1.49), (0.9, 1.49)], color=H, width=1.2, dash="dashed", arrow="->")
    c.path(bend((0.72, 1.18), (0.95, 0.72), (1.7, 0.58)), **dash)
    c.path(bend((1.7, 0.36), (0.45, 0.22), (0.36, 1.16)), color=K, width=1.2, dash="dashed", arrow="->")
    c.label((0.5, 2.35), "+", pos="center", color=NA, gap=0)
    c.label((1.3, 1.6), "+", pos="center", color=H, gap=0)
    for p, sign in (((1.22, 1.95), "+"), ((1.3, 1.22), "-"), ((1.22, 0.87), "+")):
        c.label(p, sign, pos="center", color="mutedtext", gap=0)
    c.label((0.5, 0.47), "-", pos="center", color=K, gap=0)
    f = axes(c, (0, 6), (-15, 112), (3.35, 0.5, 4.95, 2.25), nums(0, 2, 4, 6), nums(0, 50, 100), "milliseconds",
             "voltage from rest, mV")
    c.path([f(0, 0), f(6, 0)], color="light", width=0.6)
    sol = run(15, 6)
    c.path([f(q[0], q[1]) for q in sol[::4]], color="ink", width=1.5)
    for t, line, col, dx, dy in ((0.88, "m", NA, 0, 0), (1.45, "h", H, 0, 0), (2.3, "n", K, 0, 0)):
        c.point(f(t, sol[round(t / 0.005)][1]), color=col, r=2.4)
    c.text(f(1.65, 101), "$h$ shuts", pos="right", color=H, gap=0)
    c.text(f(2.6, 63), "$n$ opens", pos="right", color=K, gap=0)
    c.text(f(1.02, 38), "$m$", pos="right", color=NA, gap=0)
    c.text(f(1.02, 24), "opens", pos="right", color=NA, gap=0)
