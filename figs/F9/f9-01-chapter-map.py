"""F9, Chapter 1, fig:f9-01-chapter-map. The six stops of the chapter."""

import math

from _f9_01 import CODE, GREY, Pen, rect, tail, w, waves, words  # noqa: F401
from bhb.figlib import figure

STOPS = [["signs of", "the seasons"], ["changed", "seeds"], ["counted", "whales"], ["books", "of plants"],
         ["tested", "cures"], ["a word"]]


def dragonfly(c, x, y):
    p = Pen(c, x, y, 0.62, 20)
    for u, v in ((0.35, 0.28), (0.02, -0.02)):
        for s in (1, -1):
            p.shape([(u, 0.05 * s), (v - 0.1, 1.2 * s), (v + 0.15, 1.35 * s), (u + 0.3, 0.2 * s)], fill="white", width=0.8)
    p.line((0.6, 0), (-1.5, 0), width=2.2)
    p.dot((0.72, 0), 0.2)


def rice(c, x, y):
    c.spline([(x - 0.45, y - 0.95), (x - 0.25, y + 0.2), (x + 0.15, y + 0.8), (x + 0.7, y + 0.55)], width=1.1)
    for k, (u, v) in enumerate([(-0.3, 0.1), (-0.17, 0.45), (0.05, 0.75), (0.35, 0.8), (0.62, 0.62)]):
        for s in (1, -1):
            a = 70 - 32 * k
            p = Pen(c, x + u, y + v, 0.3, a + 55 * s)
            p.shape([(0.05, 0), (0.45, 0.2), (0.95, 0), (0.45, -0.2)], fill=GREY, width=0.7)


def book(c, x, y):
    for s in (1, -1):
        c.polygon([(x, y - 0.6), (x + s * 1.0, y - 0.42), (x + s * 1.0, y + 0.7), (x, y + 0.52)], fill="white", width=1.1)
        for k in range(3):
            c.segment((x + s * 0.2, y - 0.3 + 0.03 * s * s + 0.17 * k), (x + s * 0.8, y - 0.2 + 0.17 * k), color="muted", width=0.8)
        c.spline([(x + s * 0.5, y + 0.26), (x + s * 0.47, y + 0.4), (x + s * 0.5, y + 0.55)], color="accent", width=1.1)
        c.circle((x + s * 0.4, y + 0.4), 0.07, color="accent", fill="accent", width=0.4)
        c.circle((x + s * 0.6, y + 0.44), 0.07, color="accent", fill="accent", width=0.4)


def groups(c, x, y):
    for s, col in ((-1, "accent"), (1, "muted")):
        c.rounded_rect(x + s * 0.5 - 0.42, y - 0.7, x + s * 0.5 + 0.42, y + 0.7, 0.1, color="ink", fill="white", width=0.9)
        for i in range(2):
            for j in range(4):
                c.circle((x + s * 0.5 - 0.19 + 0.38 * i, y - 0.48 + 0.32 * j), 0.1, color=col, fill=col, width=0.4)


@figure("f9-01-chapter-map", size=(w(1), 1.85), aspect="equal",
        alt="A path with six numbered stops, each with an icon: 1, signs of the seasons, a dragonfly; 2, changed seeds, an"
            " ear of rice; 3, counted whales, a tail; 4, books of plants, an open book; 5, tested cures, two groups of"
            " dots; 6, a word, a sheet with the word Biologie.")
def chapter_map(c):
    c.view(0, 15.87, 0, 5.55)
    xs = [1.4 + 2.615 * k for k in range(6)]
    y = 2.05
    c.path([(0.2, y), (15.7, y)], color="muted", width=1.6, arrow="->")
    for k, (x, lines) in enumerate(zip(xs, STOPS)):
        c.circle((x, y), 0.36, color="ink", width=1.0, fill="white")
        c.text((x, y), str(k + 1), pos="center", size="footnotesize")
        for i, line in enumerate(lines):
            c.text((x, 1.15 - 0.5 * i), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
    top = 4.0
    dragonfly(c, xs[0] + 0.15, top)
    rice(c, xs[1], top)
    tail(c, xs[2], top - 0.7, 0.95)
    waves(c, xs[2] - 1.0, xs[2] + 1.0, top - 0.75, 3, color="ink")
    book(c, xs[3], top)
    groups(c, xs[4], top)
    rect(c, xs[5] - 1.0, top - 0.85, xs[5] + 1.0, top + 0.95, width=1.1)
    c.text((xs[5], top + 0.45), "Biologie", pos="center", size="footnotesize", color="accent")
    for k in range(3):
        c.segment((xs[5] - 0.7, top - 0.05 - 0.25 * k), (xs[5] + 0.7, top - 0.05 - 0.25 * k), color="muted", width=0.8)
    assert math.isclose(xs[5], 14.475)
