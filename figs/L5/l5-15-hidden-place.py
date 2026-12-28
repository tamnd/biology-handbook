"""L5, Chapter 15, fig:l5-15-hidden-place (05-a-place-to-hide.md). One invented place shown in three ways. A map is 0.2 degrees wide, about 22 km."""

import numpy as np

from _l5_15 import CODE, FAINT, GREY, LIGHTLEAF, SHADE, WATER, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.38
S = 1.62                          # inches for 22.2 km, the side of the cell
GAP = (W - 3 * S - 0.04) / 2
Y0 = 0.42
TRUE = np.array([0.53, 1.12])     # the true place, in inches on the map
RANDOM = np.array([1.30, 0.33])
KM = S / 22.2


def ground(c, x):
    at = lambda pts: np.asarray(pts, float) + [x, Y0]
    c.polygon(at([(0, 0), (S, 0), (S, S), (0, S)]), fill=FAINT, color="ink", width=0.8)
    c.spline(at([(0.18, 0.92), (0.30, 1.30), (0.55, 1.46), (0.80, 1.36), (0.86, 1.10), (0.66, 0.90), (0.40, 0.80)]), closed=True, fill=LIGHTLEAF, color=None)
    c.spline(at([(S, 1.18), (1.30, 1.02), (1.10, 0.66), (0.72, 0.44), (0.42, 0.30), (0.30, 0.0)]), color=WATER, width=4.5)
    c.path(at([(0, 0.62), (0.52, 0.66), (0.98, 0.92), (1.12, S)]), color="ink", width=1.5)
    c.path(at([(0, 0.62), (0.52, 0.66), (0.98, 0.92), (1.12, S)]), color="white", width=0.6)


def ring(c, x):
    c.circle(tuple(TRUE + [x, Y0]), 0.045, fill="white", color="accent", width=1.6)


@figure("l5-15-hidden-place", size=(W, H), aspect="equal",
        alt="Three copies of one drawn map with a river, a road and a wood. (a) Exact: a red point in the wood, 25 m. (b) Hidden by a platform: the edge of the map is the "
            "cell, and a black point lies far from the true place, at a random spot in the cell. (c) Rounded: a black point on a crossing of a grid, with a large circle of 8 km "
            "that holds the true place.")
def hidden_place(c):
    c.view(0, W, 0, H)
    xs = [0.02 + k * (S + GAP) for k in range(3)]
    for x, words in zip(xs, (r"(a) \textbf{exact}, 25 m", r"(b) \textbf{hidden}", r"(c) \textbf{rounded}, 8 km"), strict=True):
        ground(c, x)
        say(c, x, H - 0.13, words, pos="right")
    c.circle(tuple(TRUE + [xs[0], Y0]), 0.045, fill="accent", color=None)
    x = xs[1]
    c.polygon([(x, Y0), (x + S, Y0), (x + S, Y0 + S), (x, Y0 + S)], color="ink", width=2.4)
    ring(c, x)
    c.circle(tuple(RANDOM + [x, Y0]), 0.05, fill="ink", color=None)
    x = xs[2]
    mid = np.array([S / 2, S / 2])
    r = 8 * KM
    assert np.hypot(*(TRUE - mid)) < r < S / 2
    c.circle(tuple(mid + [x, Y0]), r, fill=None, color="ink", width=1.6)
    for k in (0.0, 0.5, 1.0):
        c.segment((x + S * k, Y0), (x + S * k, Y0 + S), color="ink", width=0.8, dash="dashed")
        c.segment((x, Y0 + S * k), (x + S, Y0 + S * k), color="ink", width=0.8, dash="dashed")
    ring(c, x)
    c.circle(tuple(mid + [x, Y0]), 0.05, fill="ink", color=None)
    c.circle((0.75, 0.14), 0.045, fill="white", color="accent", width=1.6)
    say(c, 0.87, 0.14, "true place, not shown", pos="right")
    c.circle((3.00, 0.14), 0.05, fill="ink", color=None)
    say(c, 3.12, 0.14, "what others see", pos="right")
