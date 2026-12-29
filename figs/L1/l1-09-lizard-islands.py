"""L1, Chapter 9, fig:l1-09-lizard-islands (02-islands-with-a-new-lizard.md). Where 100 anoles were after six months, without and with the larger lizard."""

import numpy as np

from _l1_09 import CODE, GREEN, GROUND, HUNTER, LEAF, SEA, lines, lizard, oval, rect, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.86
BASE = 0.62                 # the height of the ground on the page
SCALE = 6.0                 # inches on the page for one metre of height
STEMS = np.array([-0.80, -0.48, -0.14, 0.20, 0.55, 0.86])


def shrubs(c, x):
    for k, u in enumerate(STEMS):
        top = BASE + 1.72 + 0.10 * (-1) ** k
        c.spline([(x + u, BASE - 0.02), (x + u + 0.02 * (-1) ** k, BASE + 0.9), (x + u, top)], color=GREEN, width=2.0)
        for a, b in ((-0.10, -0.02), (0.10, 0.02), (0.0, 0.12)):
            c.polygon(oval(x + u + a, top + b, 0.11, 0.07, n=20), fill=LEAF, color=GREEN, width=0.6)


def dots(c, x, ground, heights, spots):
    for u in spots[:ground]:
        c.circle((x + u, BASE + 0.035), 0.034, fill="accent", color=None, n=16)
    for k, h in enumerate(heights):
        u = STEMS[k % len(STEMS)]
        c.circle((x + u + 0.045 * (-1) ** (k // len(STEMS)), BASE + SCALE * h), 0.034, fill="accent", color=None, n=16)


def heights(n, mean_all, total, low, high):
    """n heights above the ground, spread evenly in rank, so that the mean of all dots, the ground at 0, is mean_all."""
    t = (np.arange(n) + 0.5) / n
    want = mean_all * total / n
    lo, hi = 0.05, 8.0
    for _ in range(60):
        p = (lo + hi) / 2
        lo, hi = (p, hi) if (low + (high - low) * t**p).mean() > want else (lo, p)
    h = low + (high - low) * t**p
    return h[np.argsort((np.arange(n) * 7) % n)] if np.gcd(7, n) == 1 else h


@figure("l1-09-lizard-islands", size=(W, H), aspect="equal",
        alt="Two drawings of the same small island with low shrubs. Left, without the new enemy: 50 dots stand for lizards, 17 of them on the ground and 33 on the stems, and a dashed line marks a"
            " mean height of 0.10 metres. Right, with the new enemy: a larger lizard with a curled tail stands on the ground, 6 of the 50 dots are on the ground and 44 on the stems, and the dashed"
            " line is at 0.20 metres.")
def islands(c):
    c.view(0, W, 0, H)
    x1, x2, half = 1.68, 4.10, 1.10
    c.path([(0.40, BASE), (0.40, BASE + SCALE * 0.32)], color="ink", width=0.8, arrow="->")
    for h, one in ((0, "0"), (0.1, "0.1"), (0.2, "0.2"), (0.3, "0.3")):
        c.segment((0.36, BASE + SCALE * h), (0.44, BASE + SCALE * h), color="ink", width=0.8)
        say(c, 0.34, BASE + SCALE * h, one, pos="left", gap=1)
    say(c, 0.02, BASE + SCALE * 0.32 + 0.16, "height, m", pos="right", gap=0, color="mutedtext")
    for x, mean, ground, stems, low, high, title in ((x1, 0.10, 17, 33, 0.03, 0.29, "without the new enemy"), (x2, 0.20, 6, 44, 0.05, 0.30, "with the new enemy")):
        rect(c, x - half - 0.08, 0.30, x + half + 0.08, 0.50, fill=SEA, color=None)
        c.spline([(x - half, 0.44), (x - 0.95 * half, BASE - 0.04), (x - 0.7 * half, BASE), (x + 0.7 * half, BASE), (x + 0.95 * half, BASE - 0.04), (x + half, 0.44), (x, 0.40)], closed=True, fill=GROUND, color="ink", width=0.8)
        shrubs(c, x)
        c.segment((x - half, BASE + SCALE * mean), (x + half, BASE + SCALE * mean), color="ink", width=1.0, dash="dashed")
        if ground == 17:
            spots = [u for u in np.linspace(-0.96, 0.98, 26) if min(abs(u - STEMS)) > 0.045][:17]
        else:
            spots = [-0.95, -0.64, -0.32, 0.68, 0.76, 0.96]
        assert len(spots) == ground
        h = heights(stems, mean, ground + stems, low, high)
        assert abs(h.sum() / (ground + stems) - mean) < 0.002
        dots(c, x, ground, h, spots)
        lines(c, x, 0.14, [title])
    lizard(c, x2 + 0.05, BASE, 0.62, curled=True, fill=HUNTER)
