"""M2, Chapter 16, fig:m2-16-pool-with-a-blocked-exit. One pool, three states."""

from _m2_16 import bar, inch, lines, tint
from bhb.figlib import figure

X = (0.0, 1.83, 3.66)
HIGH, SIDE, OUT = 1.05, 0.72, 0.1  # inches over the ground of the pool: its rim, the side way, the main way


def state(c, x, name, level, into, main, side):
    a, y = 0.42, 0.85
    c.polygon([(x - a, y), (x + a, y), (x + a, y + level), (x - a, y + level)], fill=tint("water", 0.75), color=None)
    c.segment((x - a, y + level), (x + a, y + level), color="water", width=1.0)
    c.path([(x - a, y + HIGH), (x - a, y), (x + a, y), (x + a, y + OUT - 0.05)], color="ink", width=1.4)
    c.segment((x + a, y + OUT + 0.05), (x + a, y + SIDE - 0.03), color="ink", width=1.4)
    c.segment((x + a, y + SIDE + 0.03), (x + a, y + HIGH), color="ink", width=1.4)
    c.arrow((x - 0.15, y + HIGH + 0.42), (x - 0.15, y + HIGH - 0.1), color="water", width=into)
    if main:
        c.arrow((x + a - 0.08, y + OUT), (x + a + 0.38, y + OUT), color="water", width=main)
    else:
        bar(c, (x + a + 0.02, y + OUT), long=0.24)
    if side:
        c.arrow((x + a - 0.08, y + SIDE), (x + a + 0.38, y + SIDE), color="accent", width=side)
    # the pool after the step
    c.path([(x + 0.36, 0.52), (x + 0.36, 0.28), (x + 0.86, 0.28), (x + 0.86, 0.52)], color="ink", width=1.2)
    low = 0.15 if main else 0.05
    c.polygon([(x + 0.36, 0.28), (x + 0.86, 0.28), (x + 0.86, 0.28 + low), (x + 0.36, 0.28 + low)], fill=tint("water", 0.6), color=None)
    if main:
        c.path([(x + a + 0.38, y + OUT), (x + a + 0.38, 0.5)], color="water", width=0.9, dash="densely dotted")
    c.text((x + 0.12, 2.5), name)


@figure(
    "m2-16-pool-with-a-blocked-exit",
    size=(5.35, 2.75),
    alt=(
        "Three drawings of one pool. (a) the step works: an arrow in, a low level, a wide way out near the ground that fills a"
        " small second pool. (b) the step is blocked: a bar closes the wide way, the level stands high, and a thin arrow leaves"
        " through a side way near the rim; the second pool is almost empty. (c) less comes in: the bar is still there, a thinner"
        " arrow comes in, the level is low again and below the side way."
    ))
def pools(c):
    inch(c)
    state(c, X[0], "(a)~the step works", 0.3, 2.4, 2.4, 0)
    state(c, X[1], "(b)~the step is blocked", 0.85, 2.4, 0, 1.4)
    state(c, X[2], "(c)~less comes in", 0.34, 0.9, 0, 0)
    c.text((X[0] + 0.61, 0.13), "tyrosine")
    c.text((X[0], 0.7), "phenylalanine")
    lines(c, (X[1], 1.28), "too much|before", color="accent")
    c.text((X[1] + 0.96, 1.72), "phenylpyruvate", color="accent")
    c.text((X[1] + 0.61, 0.13), "too little after", color="accent")
