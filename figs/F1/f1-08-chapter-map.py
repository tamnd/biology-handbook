"""F1, Chapter 8, fig:chapter-map. The path of the chapter: from the jiggling molecule and the square-root law,
through the diffusion coefficient and the rule, to diffusion across scales and the wrong ideas to watch for.
"""

import numpy as np

from _f1_08 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def jiggle(c, x, y, s=0.2):
    rng = np.random.default_rng(8)
    t = np.linspace(-1, 1, 9)
    off = rng.normal(0, 1, 9)
    off[0] = off[-1] = 0.0
    pts = np.stack([x + s * t, y + 0.28 * s * off], axis=1)
    c.path(pts, width=1.1)


def root(c, x, y, s=0.22):
    ts = np.linspace(0, 1, 24)
    pts = np.stack([x - s + 2 * s * ts, y - s + 1.8 * s * np.sqrt(ts)], axis=1)
    c.path(pts, width=1.2)


def droplet(c, x, y, s=0.22):
    c.path([(x, y + s), (x + 0.7 * s, y - 0.1 * s), (x, y - 0.6 * s), (x - 0.7 * s, y - 0.1 * s), (x, y + s)],
           width=1.1, smooth=True, closed=True)
    c.text((x, y - 0.18 * s), "D", size="footnotesize")


def square(c, x, y, s=0.17):
    c.rounded_rect(x - s, y - s, x + s, y + s, 0.03, width=1.1)


def bars(c, x, y, s=0.16):
    for k, h in enumerate((0.6, 1.0, 1.5)):
        xx = x - s + k * s
        c.segment((xx, y - s), (xx, y - s + h * s), width=1.4)


STOPS = [
    (jiggle, ["The jiggling", "molecule"]),
    (root, ["The square", "root of time"]),
    (droplet, ["The diffusion", "coefficient"]),
    (square, ["Time is distance", "squared over D"]),
    (bars, ["Diffusion", "across scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-08-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the jiggling molecule, a short crooked track. Two, the square root of time, a curve"
            " that bends over as it rises. Three, the diffusion coefficient, a droplet marked D. Four, time is"
            " distance squared over D, a small square. Five, diffusion across scales, three bars of rising"
            " height. Six, wrong ideas to watch for, a warning triangle. The first four build the rule; the last"
            " two read it across scales and clear up the mistakes.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.36)
