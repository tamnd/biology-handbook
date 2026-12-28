"""F1, Chapter 3, fig:chapter-map. The path of the chapter: the piano tuners, the split into factors, a low and a high,
the geometric mean, the leaves on a tree, the check from a second direction, and the estimates across scales.
"""

from _f1_03 import w
from _f1_map import path_map
from bhb.figlib import figure


def envelope(c, x, y):
    c.rounded_rect(-0.7, -0.45, 0.7, 0.45, 0.05, width=1.0)
    c.polyline([(-0.7, 0.45), (0.0, 0.02), (0.7, 0.45)], color="muted", width=0.7)
    c.circle((0.36, -0.2), 0.17, color="accent", width=0.9)


def branch(c, x, y):
    for dy in (-0.42, 0.0, 0.42):
        c.segment((-0.55, 0.0), (0.5, dy), color="muted", width=0.8)
        c.point((0.5, dy), r=1.7)
    c.point((-0.55, 0.0), r=2.4)


def bracket(c, x, y):
    c.segment((-0.75, 0.0), (0.75, 0.0), color="muted", width=0.8)
    for s in (-1, 1):
        c.polyline([(0.28 * s, 0.34), (0.45 * s, 0.34), (0.45 * s, -0.34), (0.28 * s, -0.34)], width=1.0)


def halfway(c, x, y):
    c.segment((-0.6, 0.0), (0.6, 0.0), width=0.9)
    for dx in (-0.6, 0.6):
        c.segment((dx, -0.22), (dx, 0.22), width=0.9)
    c.point((0.0, 0.0), color="accent", r=2.4)


def tree(c, x, y):
    c.segment((0.0, -0.7), (0.0, 0.05), width=1.1)
    for p, q in (((0, -0.2), (-0.45, 0.25)), ((0, -0.05), (0.0, 0.62)), ((-0.22, 0.02), (-0.2, 0.45))):
        c.segment(p, q, width=0.8)
    c.segment((0.0, -0.2), (0.35, 0.15), width=0.8)
    c.segment((0.35, 0.15), (0.52, 0.42), color="accent", width=1.3)              # the twig
    c.segment((0.35, 0.15), (0.24, 0.45), width=0.8)


def meet(c, x, y):
    c.arrow((-0.7, 0.35), (-0.1, 0.03), width=0.9)
    c.arrow((0.7, 0.35), (0.1, 0.03), width=0.9)
    c.point((0.0, -0.05), color="accent", r=2.2)


def growing(c, x, y):
    for dx, r in ((-0.62, 0.08), (-0.28, 0.17), (0.35, 0.36)):
        c.circle((dx, 0.0), r, width=0.9, fill="white")


STOPS = [
    (envelope, ["The piano", "tuners"]),
    (branch, ["Split into", "factors"]),
    (bracket, ["A low and", "a high"]),
    (halfway, ["The geometric", "mean"]),
    (tree, ["The leaves", "on a tree"]),
    (meet, ["Check from a", "second direction"]),
    (growing, ["Estimates", "across scales"]),
]


@figure("f1-03-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with seven stops, in two rows, each read from left to right, each with a small icon. The"
            " piano tuners: an envelope with a ringed answer. Split into factors: a number branching into a"
            " product of smaller numbers. A low and a high: a bracket on a line. The geometric mean: a point"
            " halfway between a low and a high on a scale of tens. The leaves on a tree: a tree with a twig"
            " picked out. Check from a second direction: two arrows meeting. Estimates across scales: a row of"
            " things of growing size.")
def chapter_map(c):
    path_map(c, STOPS, fit=1.0)
