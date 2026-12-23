"""F1, Chapter 6, fig:chapter-map. The path of the chapter: from the dilute tube and the measured crowd, through the

room that is left and the gap to the next molecule, to what crowding does, and the wrong ideas to watch for.
"""

from _f1_06 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def tube(c, x, y, s=0.14):
    c.rounded_rect(x - s, y - s * 1.6, x + s, y + s * 1.6, s, width=1.0)
    c.segment((x - s, y + s * 0.4), (x + s, y + s * 0.4), width=0.8)


def part_square(c, x, y, s=0.17):
    c.rounded_rect(x - s, y - s, x + s, y + s, 0.03, width=1.0)
    c.segment((x - s, y), (x + s, y), width=0.8)
    for dx in (-0.5, 0.0, 0.5):
        c.circle((x + dx * s, y - s * 0.5), s * 0.28, width=0.7)


def two_balls(c, x, y, s=0.16):
    c.circle((x - s, y), s * 0.7, width=1.0)
    c.circle((x + s, y), s * 0.7, width=1.0)
    c.segment((x - s, y - s * 1.2), (x + s, y - s * 1.2), width=0.8, arrow="<->")


def short_arrow(c, x, y, s=0.18):
    for dx in (-0.7, 0.0, 0.7):
        for dy in (-0.7, 0.7):
            c.circle((x + dx * s, y + dy * s), s * 0.26, width=0.6)
    c.path([(x - s, y - s * 0.3), (x - s * 0.2, y + s * 0.3), (x + s * 0.3, y - s * 0.2), (x + s, y + s * 0.3)],
           width=1.1, arrow="->")


def bars(c, x, y, s=0.16):
    for k, h in enumerate((0.6, 1.0, 1.5)):
        xx = x - s + k * s
        c.segment((xx, y - s), (xx, y - s + h * s), width=1.4)


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, tube, "1", ["Not dilute", "water"]),
    (3.0, part_square, "2", ["How much room", "is left"]),
    (5.0, two_balls, "3", ["How far to the", "next molecule"]),
    (7.0, short_arrow, "4", ["What crowding", "does"]),
    (9.0, bars, "5", ["Crowds across", "scales"]),
    (11.0, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-06-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, not dilute water, a test"
            " tube. Two, how much room is left, a square part filled with shapes. Three, how far to the next molecule,"
            " two balls with a gap marked between them. Four, what crowding does, a short crooked arrow among shapes."
            " Five, crowds across scales, a stack of bars. Six, wrong ideas to watch for, a warning triangle. The"
            " first four build the picture; the last two gather it and clear up the mistakes.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
