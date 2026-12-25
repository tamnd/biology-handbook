"""F1, Chapter 16, fig:chapter-map. The path of the chapter: from the trail back to a number's source, through the

line between primary and secondary and the parts a number carries, to the two warning numbers, the number file,
and the wrong ideas to watch for.
"""

from _f1_16 import CODE, document, drawer, magnifier, warning, w  # noqa: F401
from bhb.figlib import figure, tint


def trail_icon(c, x, y, s=0.16):
    document(c, x + s * 0.2, y, s=s * 0.9)
    magnifier(c, x - s * 0.5, y + s * 0.3, s=s * 1.2)


def sources_icon(c, x, y, s=0.16):
    document(c, x - s * 0.55, y, s=s * 0.95)
    c.rounded_rect(x + s * 0.1, y - s * 0.5, x + s * 0.8, y + s * 0.5, 0.02, color="muted", width=0.7)
    c.rounded_rect(x + s * 0.25, y - s * 0.35, x + s * 0.95, y + s * 0.65, 0.02, color="muted", width=0.7)


def card_icon(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.6, y - s * 0.7, x + s * 0.6, y + s * 0.7, 0.03, color="ink", width=0.9,
                   fill=tint("ink", 0.95))
    for k in range(3):
        yy = y + s * 0.3 - s * 0.35 * k
        c.segment((x - s * 0.4, yy), (x + s * 0.4, yy), color="muted", width=0.7)


def lost_icon(c, x, y, s=0.16):
    document(c, x, y, s=s * 1.1)
    c.text((x, y - 0.1), "?", size="footnotesize")


def file_icon(c, x, y, s=0.16):
    drawer(c, x, y, s=s * 1.3)


STOPS = [
    (1.0, trail_icon, "1", ["Tracing a", "number back"]),
    (3.3, sources_icon, "2", ["Primary against", "secondary"]),
    (5.6, card_icon, "3", ["The method and", "the condition"]),
    (7.9, lost_icon, "4", ["A number that", "lost its source"]),
    (10.2, file_icon, "5", ["The number file", "of this handbook"]),
    (12.5, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-16-chapter-map", size=(w(0.95), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, tracing a number"
            " back, a magnifying glass over a page. Two, primary against secondary, a single document beside a"
            " stack of copies. Three, the method and the condition, a labelled card. Four, a number that lost its"
            " source, a page with a question mark. Five, the number file of this handbook, a small filing drawer."
            " Six, wrong ideas to watch for, a warning triangle. The first stop teaches the trail back, the next"
            " two open up what a number carries, the fourth takes the warnings apart, the fifth shows the number"
            " file, and the last gives the cautions.")
def chapter_map(c):
    c.path([(0.4, 0), (13.1, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.38, color="muted", width=0.8, fill=tint("ink", 0.96))
        icon(c, x, 0.95)
        c.text((x, 0.42), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
