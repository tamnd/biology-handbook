"""L1, Chapter 8, fig:l1-08-opening-plate (index.md). Two bands of barnacles on a rock at low tide. Our own drawing; the
animals are much larger than in life."""

import numpy as np

from _l1_08 import CODE, ROCK, SEA, STRONG, WEAK, from_above, lead, rect, say, sea, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
EDGE = np.array([(0.0, 0.30), (0.45, 0.55), (0.85, 0.95), (1.15, 1.45), (1.55, 1.95), (2.05, 2.45), (2.55, 2.85), (3.10, 3.08), (3.80, 3.16)])


def pack(x1, y0, y1, step, r, key):
    """Middles of animals in rows between the heights y0 and y1, to the right of the edge of the rock."""
    g, out = sh.rng("rock", key), []
    for j, y in enumerate(np.arange(y0, y1 + 1e-6, step * 0.90)):
        x0 = np.interp(y, EDGE[:, 1], EDGE[:, 0]) + r + 0.05
        for x in np.arange(x0 + (j % 2) * step / 2, x1, step):
            out.append((x + g.uniform(-0.10, 0.10) * step, y + g.uniform(-0.08, 0.08) * step))
    return out


@figure("l1-08-opening-plate", size=(W, H), aspect="equal",
        alt="A sloping rock on a shore at low tide, the sea at the lower left. A band of small grey barnacles runs along the upper part, a crowded band of larger white ones covers the lower"
            " part. In a narrow strip between them both kinds stand. Above the upper band the rock is bare.")
def opening_plate(c):
    c.view(0, W, 0, H)
    right = 3.80
    edge = sh.spline(EDGE, n=10)
    c.polygon([(0, 0), *edge, (right, 0)], fill=ROCK, color=None)
    c.path(edge, color="ink", width=1.2)
    c.segment((right, 0.42), (right, EDGE[-1][1]), color="ink", width=1.0)
    for k, (x, y) in enumerate(pack(right - 0.12, 0.52, 1.36, 0.245, 0.115, "low")):
        from_above(c, x, y, 0.115, STRONG, key=f"l{k}")
    for k, (x, y) in enumerate(pack(right - 0.12, 1.60, 1.76, 0.30, 0.10, "both")):
        from_above(c, x, y, 0.10, STRONG, key=f"b{k}") if k % 2 else from_above(c, x, y, 0.062, WEAK, key=f"b{k}", plates=False)
    for k, (x, y) in enumerate(pack(right - 0.08, 1.96, 2.44, 0.155, 0.062, "high")):
        from_above(c, x, y, 0.062, WEAK, key=f"h{k}", plates=False)
    rect(c, 0, 0, right, 0.40, fill=SEA, color=None)
    sea(c, 0, right, 0.40, waves=14, color="water", width=1.4)
    sea(c, 0.3, 1.5, 0.22, high=0.02, waves=6, color="water", width=0.8)
    sea(c, 1.9, 3.3, 0.14, high=0.02, waves=7, color="water", width=0.8)
    for y0, y1, name in ((2.56, 3.12, "bare rock"), (1.90, 2.50, "small barnacles"), (1.52, 1.84, "both"), (0.44, 1.46, "large barnacles"), (0.02, 0.36, "sea")):
        c.segment((right + 0.12, y0), (right + 0.12, y1), color="muted", width=1.6)
        say(c, right + 0.19, (y0 + y1) / 2, name, pos="right")
