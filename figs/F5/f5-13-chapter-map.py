"""F5, Chapter 13, fig:f5-13-chapter-map (index.md). The nine stops of the chapter in three rows, each with a small
drawing."""

import numpy as np

from _f5_13 import ACTIVATOR, CODE, HERE, INHIBITOR, half_height, lines, small_wave, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.3
R = 0.29


def frame(c, x, y):
    c.path([(x - 0.18, y + 0.17), (x - 0.18, y - 0.15), (x + 0.2, y - 0.15)], color="ink", width=0.8)


def straight(c, x, y):
    frame(c, x, y)
    c.segment((x - 0.18, y - 0.15), (x + 0.18, y + 0.14), color="ink", width=0.8)
    for q in (0.2, 0.42, 0.62, 0.85):
        c.circle((x - 0.18 + 0.36 * q, y - 0.15 + 0.29 * q), 0.024, color=None, fill="ink", n=12)


def bars(c, x, y):
    for k, h in enumerate((0.07, 0.2, 0.3, 0.2, 0.07)):
        c.rounded_rect(x - 0.2 + 0.08 * k, y - 0.15, x - 0.13 + 0.08 * k, y - 0.15 + h, 0.008, color=HERE, width=0.6, fill=tint(HERE, 0.7))


def grown(c, x, y):
    for k, h in enumerate((0.3, 0.29, 0.25, 0.14, 0.04)):
        c.rounded_rect(x - 0.2 + 0.08 * k, y - 0.15, x - 0.13 + 0.08 * k, y - 0.15 + h, 0.008, color=HERE, width=0.6, fill=tint(HERE, 0.7))


def running(c, x, y):
    t = np.linspace(-0.2, 0.2, 30)
    for shift, dash in ((-0.07, "solid"), (0.06, "solid")):
        c.path([(x + a, y - 0.13 + 0.24 * small_wave((a - shift) / 0.03)) for a in t], color=HERE, width=1.2, dash=dash)
    c.arrow((x - 0.07, y - 0.01), (x + 0.06, y - 0.01), width=0.8)


def channel(c, x, y):
    c.rounded_rect(x - 0.21, y - 0.07, x + 0.21, y + 0.07, 0.03, color="ink", width=0.8, fill="white")
    for a, b in ((-0.17, 0.02), (-0.15, -0.03), (-0.11, 0.03), (-0.1, -0.02), (-0.05, 0.01), (-0.04, -0.04), (0.02, 0.02), (0.08, -0.02)):
        c.circle((x + a, y + b), 0.018, color=None, fill=HERE, n=10)


def two(c, x, y):
    for m, high in ((-1, 0.2), (1, 0.08)):
        c.rounded_rect(x + m * 0.105 - 0.095, y - 0.14, x + m * 0.105 + 0.095, y + 0.14, 0.03, color="ink", width=0.8, fill="white")
        c.rounded_rect(x + m * 0.105 - 0.06, y - 0.12, x + m * 0.105 - 0.01, y - 0.12 + high, 0.005, color=None, fill=ACTIVATOR)
        c.rounded_rect(x + m * 0.105 + 0.01, y - 0.12, x + m * 0.105 + 0.06, y, 0.005, color=None, fill=INHIBITOR)


def fish(c, x, y):
    q = np.linspace(0, 0.88, 30)
    h = half_height(q) * 0.42
    a = x - 0.21 + 0.42 * q
    c.polygon([(x + 0.14, y + 0.02), (x + 0.21, y + 0.06), (x + 0.21, y - 0.06), (x + 0.14, y - 0.02)], fill="dna", color="ink", width=0.5)
    c.path(list(zip(a, y + h, strict=True)) + list(zip(a[::-1], y - h[::-1], strict=True)), closed=True, fill="dna", color="ink", width=0.6)
    for s in (0.26, 0.47, 0.68):
        k = 0.42 * float(half_height(s)) * 0.93
        c.segment((x - 0.21 + 0.42 * s, y - k), (x - 0.21 + 0.42 * s, y + k), color="white", width=1.6)


def sizes(c, x, y):
    for a, s in ((-0.17, 0.02), (-0.08, 0.05), (0.1, 0.105)):
        c.circle((x + a, y), s, color=HERE, width=0.9, fill=tint(HERE, 0.75), n=24)


def crossed(c, x, y):
    c.rounded_rect(x - 0.17, y - 0.12, x + 0.17, y + 0.13, 0.05, color="ink", width=0.8, fill="white")
    for k in range(3):
        c.segment((x - 0.11, y + 0.06 - 0.06 * k), (x + 0.11, y + 0.06 - 0.06 * k), color="muted", width=0.8)
    c.segment((x - 0.2, y - 0.16), (x + 0.2, y + 0.17), color="ink", width=1.3)


TOP, MID, LOW = 2.72, 1.62, 0.52
STOPS = [
    (0.62, TOP, straight, ["A straight line"]),
    (1.6, TOP, bars, ["Mixing"]),
    (2.65, TOP, grown, ["Growth joins in"]),
    (3.7, TOP, running, ["How fast"]),
    (4.72, TOP, channel, ["The test"]),
    (1.6, MID, two, ["Two substances"]),
    (3.7, MID, fish, ["Real animals"]),
    (1.6, LOW, sizes, ["Across scales"]),
    (3.7, LOW, crossed, ["Wrong ideas"]),
]


@figure("f5-13-chapter-map", size=(W, H), aspect="equal",
        alt="A path with nine stops in three rows, each with a small drawing. Under the heading things that spread: 1, a"
            " straight line; 2, mixing; 3, growth joins in; 4, how fast; 5, the test. Under the heading patterns that"
            " stand still: 6, two substances; 7, real animals. Under the heading looking back: 8, across scales; 9,"
            " wrong ideas.")
def chapter_map(c):
    c.view(0, W, 0, H)
    r, xr, xl = 0.14, 5.2, 0.1
    turn = np.radians(np.linspace(0, 90, 10))
    path = [(xl, TOP)]
    for a, b in ((TOP, MID), (MID, LOW)):
        half = b + 0.56
        path += [(xr - r + r * np.sin(t), a - r + r * np.cos(t)) for t in turn]
        path += [(xr - r + r * np.cos(t), half + r - r * np.sin(t)) for t in turn]
        path += [(xl + r - r * np.sin(t), half - r + r * np.cos(t)) for t in turn]
        path += [(xl + r - r * np.cos(t), b + r - r * np.sin(t)) for t in turn]
    c.path(path + [(5.2, LOW)], color="muted", width=1.1, arrow="->")
    for y, words in ((TOP, "things that spread"), (MID, "patterns that stand still"), (LOW, "looking back")):
        c.text((2.65, y + 0.41), words, color="mutedtext")
    for k, (x, y, icon, title) in enumerate(STOPS):
        c.circle((x, y), R, color="ink", width=0.8, fill="white")
        icon(c, x, y)
        lines(c, x, y - R - 0.11, [f"{k + 1}~~{title[0]}", *title[1:]])
