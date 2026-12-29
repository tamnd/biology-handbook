"""F5, Chapter 2, fig:f5-02-cobweb-attracts (04-walking-on-a-cobweb.md). A cobweb in the four steps of
mech:f5-02-cobweb: the walk from 289 plants to the fixed point at 1,000, for a factor of 1.5."""

from _f5_02 import CODE, K, axes, crowded, w, web  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:f5-02-cobweb
START, LAM = 289, 1.5
STEPS = [(1, True, [289], [392], "up to the curve"),
         (1, False, [392], [392], "across to the diagonal"),
         (3, False, [289], [636], "and again"),
         (12, False, [289], [], "twelve years")]


def rule(n):
    return crowded(n, LAM)


@figure("f5-02-cobweb-attracts", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Four copies of a graph with a dashed diagonal and a curve that meets it at 1,000 plants. A line goes from"
            " 289 up to the curve, across to the diagonal, up and across again, and ends at a filled circle at 1,000.")
def attracts(cs):
    for c, (steps, half, xs, ys, name) in zip(cs, STEPS):
        c.view(0, 2.55, 0, 1.6)
        f = axes(c, (0, 1200), (0, 1200), (0.5, 0.4, 2.35, 1.32), [(0, "0")] + [(q, str(q)) for q in xs] + [(K, "1,000")],
                 [(0, "0")] + [(q, str(q)) for q in ys] + [(K, "1,000")], "plants this year", "plants next year")
        c.segment(f(0, 0), f(1200, 1200), color="muted", width=0.6, dash="dashed")
        c.path([f(12 * i, rule(12 * i)) for i in range(101)], color="accent", width=1.2)
        c.path([f(*p) for p in web(rule, START, steps, half=half)], color="ink", width=1.0,
               arrow="->" if steps < 12 else None)
        if steps == 12:
            c.point(f(K, K), r=2.4)
        c.caption = name
