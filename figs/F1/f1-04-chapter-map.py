"""F1, Chapter 4, fig:chapter-map. The path of the chapter: gather a handful of numbers, meet the twenty, use a
benchmark, give each its condition, place the set across the scales, and clear up the wrong ideas.
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def card(c, x, y, s=0.2):
    c.rounded_rect(x - s * 1.3, y - s, x + s * 1.3, y + s, 0.04, width=1.0)
    for k in range(2):
        c.segment((x - s * 0.9, y - s * 0.3 + k * s * 0.6), (x + s * 0.9, y - s * 0.3 + k * s * 0.6), width=0.6)


def list_icon(c, x, y, s=0.17):
    for k in range(3):
        yy = y + s * 0.9 - k * s * 0.9
        c.point((x - s * 1.5, yy), r=1.0)
        c.segment((x - s * 1.0, yy), (x + s * 1.4, yy), width=0.8)


def check_cross(c, x, y, s=0.2):
    c.path([(x - s * 1.5, y), (x - s * 0.8, y - s * 0.8), (x - s * 0.1, y + s)], width=1.1)
    c.segment((x + s * 0.6, y - s * 0.7), (x + s * 1.5, y + s * 0.7), width=0.9)
    c.segment((x + s * 0.6, y + s * 0.7), (x + s * 1.5, y - s * 0.7), width=0.9)


def thermo(c, x, y, s=0.22):
    c.segment((x, y - s * 0.4), (x, y + s * 1.2), width=1.1)
    c.circle((x, y - s * 0.7), 0.1, width=1.0, fill="white")


def bands(c, x, y, s=0.18):
    for k in range(4):
        yy = y - s * 1.2 + k * s * 0.8
        c.segment((x - s * 1.4, yy), (x + s * 1.4, yy), width=0.9)


def warning(c, x, y, s=0.26):
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, card, "1", ["A handful", "of numbers"]),
    (3.0, list_icon, "2", ["The twenty", "to know"]),
    (5.0, check_cross, "3", ["How to use", "a benchmark"]),
    (7.0, thermo, "4", ["Every number,", "a condition"]),
    (9.0, bands, "5", ["Across", "scales"]),
    (11.0, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-04-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, a handful of numbers, a"
            " small card. Two, the twenty to know, a list. Three, how to use a benchmark, a tick and a cross for"
            " checking. Four, every number has a condition, a thermometer. Five, across scales, a ladder of four"
            " bands. Six, wrong ideas to watch for, a warning triangle. The first two gather the set; the middle two"
            " use it and condition it; the last two place it and clear up mistakes.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
