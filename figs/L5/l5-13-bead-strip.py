"""L5, Chapter 13, fig:l5-13-bead-strip (01-beads-in-a-jar.md). How two handfuls give a number, in four steps."""

import numpy as np

from _l5_13 import BROWN, CODE, RED, bead, jar, say, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:l5-13-share
M, C, R, N = 12, 10, 3, 40
assert M * C / R == N
r = 0.043
MIXED = {1, 4, 9, 11, 16, 18, 20, 25, 28, 31, 35, 38}
assert len(MIXED) == M


def fill(p, x, y, n, red=()):
    """n beads in rows of six in a jar whose floor has its middle at (x, y)."""
    for k in range(n):
        row, col = divmod(k, 6)
        bead(p, x + (col - 2.5) * 0.098 + (0.012 if row % 2 else -0.012), y + 0.065 + 0.092 * row, r, red=k in red)


def bar(p, x0, y, wide, parts, red):
    d = wide / parts
    for k in range(parts):
        p.polygon([(x0 + d * k, y), (x0 + d * (k + 1), y), (x0 + d * (k + 1), y + 0.13), (x0 + d * k, y + 0.13)], fill=RED if k < red else "white", color="ink", width=0.5)


@figure("l5-13-bead-strip", size=(w(1), 1.85), panels=4,
        alt="Four panels. Panel 1, first handful: a jar with white beads, and twelve red beads beside it. Panel 2, mix: the jar with forty beads, twelve of them red."
            " Panel 3, second handful: ten beads, three red and seven white. Panel 4, compare: a short bar with three of ten parts red above a long bar with 12 of 40 parts red.")
def bead_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0, 1, 0, 1.25)
    jar(p1, 0.33, 0.12, 0.66, 0.95)
    fill(p1, 0.33, 0.12, N - M)
    for k in range(M):
        bead(p1, 0.76 + 0.1 * (k % 3), 0.17 + 0.1 * (k // 3), r, red=True)
    p1.caption = "first handful"
    jar(p2, 0.5, 0.12, 0.66, 0.95)
    fill(p2, 0.5, 0.12, N, red=MIXED)
    t = np.linspace(-0.5, 0.5, 12)
    for m in (1, -1):
        p2.path(np.stack([0.5 + m * (0.4 + 0.05 * np.cos(2.6 * t)), 0.55 + 0.42 * t], axis=1), color="accent", width=1.4, arrow="->")
    p2.caption = "mix"
    # a cupped hand from the side
    p3.spline([(0.03, 0.62), (0.1, 0.42), (0.3, 0.25), (0.55, 0.2), (0.74, 0.28), (0.9, 0.46), (0.97, 0.66), (0.91, 0.68), (0.82, 0.55), (0.68, 0.44), (0.5, 0.4), (0.3, 0.44), (0.17, 0.55), (0.1, 0.66)],
              closed=True, fill=tint(BROWN, 0.6), color="ink", width=1.0)
    for k, (a, b) in enumerate([(0.34, 0.5), (0.45, 0.46), (0.56, 0.46), (0.67, 0.5), (0.28, 0.6), (0.39, 0.585), (0.505, 0.56), (0.62, 0.585), (0.73, 0.6), (0.45, 0.665)]):
        bead(p3, a, b, 0.053, red=k in (1, 4, 8))
    say(p3, 0.5, 0.95, "3 of 10")
    p3.caption = "second handful"
    say(p4, 0.5, 1.02, "3 of 10")
    bar(p4, 0.02, 0.76, 0.42, C, R)
    bar(p4, 0.02, 0.36, 0.96, N, M)
    for a, b in ((0.02, 0.02), (0.02 + 0.42 * R / C, 0.02 + 0.96 * M / N), (0.44, 0.98)):
        p4.segment((a, 0.75), (b, 0.50), color="muted", width=0.8, dash="dashed")
    say(p4, 0.5, 0.18, "12 of 40")
    p4.caption = "compare"
