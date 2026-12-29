"""M2, Chapter 1, fig:m2-01-pool. The same pool at three times; the marked molecules go, the size stays."""

import numpy as np
from _m2_01 import inch, pool
from bhb.figlib import figure

TIMES = [("0", 20), ("24", 7), ("48", 3)]


@figure(
    "m2-01-pool",
    size=(5.35, 2.5),
    alt=(
        "Three basins with the same height of water, at 0, 24 and 48 minutes. An arrow goes in at the upper left and an arrow of"
        " the same size goes out at the lower right of each, both marked 10 grams an hour. Each basin holds 20 discs. At 0 minutes"
        " all 20 are full, after 24 minutes 7 are full and 13 open, after 48 minutes 3 are full and 17 open."
    ))
def pools(c):
    inch(c)
    for k, (t, full) in enumerate(TIMES):
        x = 1.8 * k
        top = pool(c, x, 0, 1.12, 1.15, 0.8)
        spots = [(x - 0.42 + 0.21 * i, 0.13 + 0.22 * j) for j in range(4) for i in range(5)]
        on = set(np.random.RandomState(3 + k).permutation(20)[:full])
        for i, p in enumerate(spots):
            c.circle(p, 0.065, n=24, fill="accent" if i in on else "white", color="accent" if i in on else "ink", width=0.9, layer=5)
        c.path([(x - 0.74, 1.45), (x - 0.36, 1.45), (x - 0.36, top + 0.04)], color="water", width=2.0, arrow="->")
        c.path([(x + 0.57, 0.08), (x + 0.78, 0.08), (x + 0.78, -0.22)], color="water", width=2.0, arrow="->")
        c.text((x + 0.14, 1.45), "10 g an hour")
        c.text((x + 0.02, -0.42), "after " + t + " min" if k else "at the start")
