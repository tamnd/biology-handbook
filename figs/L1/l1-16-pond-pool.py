"""L1, Chapter 16, fig:l1-16-pond-pool. A pond as a pool, and the red water that is left in it. Made-up numbers."""

from _l1_16 import CODE, SOIL, WATER, bend, flow, frame, grass, slab, w, words  # noqa: F401
from bhb.figlib import figure


def stained(days, pool=200.0, flow_a_day=10.0):
    """The red water at the start of each day, line by line as in the table."""
    left = [pool]
    for _ in range(days):
        left.append(left[-1] - flow_a_day * left[-1] / pool)
    return left


@figure("l1-16-pond-pool", size=(w(1), 2.45), panels=2, cols=2, aspect="auto", share=False,
        alt="Panel a, a pond in a cut: a ditch brings 10 tonnes a day, a pipe takes 10 tonnes away, and the pond holds 200 tonnes."
            " Panel b, the red water left against the days from 0 to 80: dots fall from 200 to about 100 near day 14 and 72 at"
            " day 20. A dashed line marks 20 days.")
def pond_pool(a, b):
    a.view(0, 10, 0, 8)
    basin = [(1.9, 5.0), *bend((2.0, 4.6), (2.4, 1.6), (5.0, 1.5)), *bend((5.0, 1.5), (7.5, 1.6), (7.9, 4.0))]
    a.polygon([(0, 5.4), (1.5, 5.4), *basin, (8.1, 5.4), (10, 5.4), (10, 0.3), (0, 0.3)], fill=SOIL, color="ink", width=0.8)
    a.polygon([(0, 5.4), (0, 5.05), (1.75, 5.05), (2.05, 4.55), (7.8, 4.55), (7.95, 4.55), (7.95, 4.75), (1.95, 4.75), (1.6, 5.3), (0, 5.3)],
              fill=WATER, color=None)
    a.polygon([(2.0, 4.6), *basin[1:], (7.95, 4.7), (2.0, 4.7)], fill=WATER, color="water", width=0.6)
    slab(a, 7.75, 10, 3.55, 4.05, WATER, width=0.9)
    for x in (0.5, 1.2, 8.6, 9.3):
        grass(a, x, 5.4, 0.8)
    flow(a, (0.3, 6.6), (1.9, 6.6), (2.7, 4.95), color="accent")
    flow(a, (8.1, 3.8), (8.8, 3.8), (9.7, 3.8), color="accent")
    words(a, 0.1, 7.3, "10 tonnes a day", pos="right", gap=0)
    words(a, 9.95, 2.15, "10 tonnes", pos="left", gap=0)
    words(a, 9.95, 1.35, "a day", pos="left", gap=0)
    words(a, 4.8, 3.3, "200 tonnes")
    a.caption = "the pond"
    frame(b, (0, 80), (0, 200), xname="days", yname="red water left, tonnes", xticks=(0, 20, 40, 60, 80), yticks=(0, 50, 100, 150, 200))
    b.segment((20, 0), (20, 190), color="ink", width=0.9, dash="dashed")
    left = stained(80)
    for d in range(0, 81, 2):
        b.point((d, left[d]), color="accent", r=1.6)
    b.text((21, 175), "mean stay, 20 days", pos="right", gap=2, size="footnotesize")
    b.caption = "the red water"
