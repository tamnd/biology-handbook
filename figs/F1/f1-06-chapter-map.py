"""F1, Chapter 6, fig:chapter-map. The path of the chapter: from the dilute tube and the measured crowd, through the
room that is left and the gap to the next molecule, to what crowding does, and the wrong ideas to watch for.
"""

from _f1_06 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def tube(c, x, y):
    c.path([(-0.08, 0.24), (-0.08, -0.14)], width=1.0)
    c.path([(0.08, 0.24), (0.08, -0.14)], width=1.0)
    c.arc((0.0, -0.14), 0.08, 180, 360, width=1.0)
    c.segment((-0.11, 0.24), (0.11, 0.24), width=1.0)
    c.segment((-0.08, 0.06), (0.08, 0.06), color="muted", width=0.8)


def part_square(c, x, y, s=0.17):
    c.rounded_rect(x - s, y - s, x + s, y + s, 0.03, width=1.0)
    c.segment((x - s, y), (x + s, y), width=0.8)
    for dx in (-0.5, 0.0, 0.5):
        c.circle((x + dx * s, y - s * 0.5), s * 0.28, width=0.7)


def two_balls(c, x, y, s=0.16):
    c.circle((x - s, y), s * 0.7, width=1.0)
    c.circle((x + s, y), s * 0.7, width=1.0)
    c.segment((x - s, y - s * 1.2), (x + s, y - s * 1.2), width=0.8, arrow="<->")


def short_arrow(c, x, y):
    for px, py in ((-0.16, 0.16), (0.02, 0.19), (0.19, 0.1), (-0.19, -0.1), (-0.02, -0.18), (0.16, -0.16)):
        c.circle((px, py), 0.055, width=0.7)
    c.path([(-0.24, 0.02), (-0.08, 0.05), (0.0, -0.06), (0.22, 0.0)], color="accent", width=1.1, arrow="->")


def bars(c, x, y, s=0.16):
    for k, h in enumerate((0.6, 1.0, 1.5)):
        xx = x - s + k * s
        c.segment((xx, y - s), (xx, y - s + h * s), width=1.4)


STOPS = [
    (tube, ["Not dilute", "water"]),
    (part_square, ["How much room", "is left"]),
    (two_balls, ["How far to the", "next molecule"]),
    (short_arrow, ["What crowding", "does"]),
    (bars, ["Crowds across", "scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-06-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, not dilute water, a test tube. Two, how much room is left, a square part filled with"
            " shapes. Three, how far to the next molecule, two balls with a gap marked between them. Four, what"
            " crowding does, a short crooked arrow among shapes. Five, crowds across scales, a stack of bars."
            " Six, wrong ideas to watch for, a warning triangle. The first four build the picture; the last two"
            " gather it and clear up the mistakes.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.33)
