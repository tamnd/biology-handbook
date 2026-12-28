"""F1, Chapter 16, fig:chapter-map. The path of the chapter: from the trail back to a number's source, through the
line between primary and secondary and the parts a number carries, to the two warning numbers, the number file,
and the wrong ideas to watch for.
"""

from _f1_16 import document, drawer, magnifier, w
from _f1_map import path_map, warning
from bhb.figlib import figure, tint


def trail_icon(c, x, y, s=0.16):
    document(c, x + s * 0.25, y + s * 0.05, s=s * 1.2)
    magnifier(c, x - s * 0.55, y - s * 0.25, s=s * 1.1)


def sources_icon(c, x, y, s=0.16):
    document(c, x - s * 0.5, y, s=s * 0.95)
    for k in (2, 1, 0):                                      # the stack of copies
        dx, dy = s * (0.3 + 0.13 * k), s * (-0.12 + 0.13 * k)
        c.rounded_rect(x + dx - s * 0.22, y + dy - s * 0.42, x + dx + s * 0.32, y + dy + s * 0.36, 0.01,
                       color="muted", width=0.7, fill="white")


def card_icon(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.6, y - s * 0.7, x + s * 0.6, y + s * 0.7, 0.03, color="ink", width=0.9,
                   fill=tint("ink", 0.95))
    for k in range(3):
        yy = y + s * 0.3 - s * 0.35 * k
        c.segment((x - s * 0.4, yy), (x + s * 0.4, yy), color="muted", width=0.7)


def lost_icon(c, x, y, s=0.16):
    document(c, x, y, s=s * 1.6, lines=0)
    c.text((x, y - 0.01), "?", size="footnotesize")


def file_icon(c, x, y, s=0.16):
    drawer(c, x, y, s=s * 1.9)


STOPS = [
    (trail_icon, ["Tracing a", "number back"]),
    (sources_icon, ["Primary against", "secondary"]),
    (card_icon, ["The method and", "the condition"]),
    (lost_icon, ["A number that", "lost its source"]),
    (file_icon, ["The number file", "of this handbook"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-16-chapter-map", size=(w(0.95), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, tracing a number back, a magnifying glass over a page. Two, primary against secondary,"
            " a single document beside a stack of copies. Three, the method and the condition, a labelled card."
            " Four, a number that lost its source, a page with a question mark. Five, the number file of this"
            " handbook, a small filing drawer. Six, wrong ideas to watch for, a warning triangle. The first stop"
            " teaches the trail back, the next two open up what a number carries, the fourth takes the warnings"
            " apart, the fifth shows the number file, and the last gives the cautions.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.21)
