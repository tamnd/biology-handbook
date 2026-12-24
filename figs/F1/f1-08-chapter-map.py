"""F1, Chapter 8, fig:chapter-map. The path of the chapter: from the jiggling molecule and the square-root law,

through the diffusion coefficient and the rule, to diffusion across scales and the wrong ideas to watch for.
"""

import numpy as np

from _f1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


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


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, jiggle, "1", ["The jiggling", "molecule"]),
    (3.0, root, "2", ["The square", "root of time"]),
    (5.0, droplet, "3", ["The diffusion", "coefficient"]),
    (7.0, square, "4", ["Time is distance", "squared over D"]),
    (9.0, bars, "5", ["Diffusion", "across scales"]),
    (11.0, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-08-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, the jiggling molecule, a"
            " short crooked track. Two, the square root of time, a curve that bends over as it rises. Three, the"
            " diffusion coefficient, a droplet marked D. Four, time is distance squared over D, a small square. Five,"
            " diffusion across scales, three bars of rising height. Six, wrong ideas to watch for, a warning triangle."
            " The first four build the rule; the last two read it across scales and clear up the mistakes.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
