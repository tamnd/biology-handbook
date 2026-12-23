"""F1, Chapter 1, fig:chapter-map. The path of the chapter: from the tour of sizes, through powers of ten and the

size of a cell, to reading a size off a picture, the whole ladder together, and the wrong ideas to watch for.
"""

from _f1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def rungs(c, x, y, s=0.14):
    for k in range(3):
        c.segment((x - s * 1.4, y - s + k * s), (x + s * 1.4, y - s + k * s), width=1.0)
    c.segment((x - s * 1.4, y - s), (x - s * 1.4, y + s), width=1.0)
    c.segment((x + s * 1.4, y - s), (x + s * 1.4, y + s), width=1.0)


def times_ten(c, x, y):
    c.text((x, y), r"\times 10", size="footnotesize")


def cell_icon(c, x, y):
    c.circle((x, y), 0.2)
    c.circle((x + 0.07, y - 0.04), 0.08)


def ruler(c, x, y, s=0.22):
    c.rounded_rect(x - s * 1.5, y - s * 0.5, x + s * 1.5, y + s * 0.5, 0.03)
    for k in range(-1, 2):
        c.segment((x + k * s, y + s * 0.5), (x + k * s, y + s * 0.1), width=0.8)


def wide_rungs(c, x, y, s=0.18):
    c.segment((x - s * 1.6, y - s * 1.3), (x - s * 1.6, y + s * 1.3), width=1.0)
    c.segment((x + s * 1.6, y - s * 1.3), (x + s * 1.6, y + s * 1.3), width=1.0)
    for k in range(5):
        yy = y - s * 1.3 + k * s * 0.65
        c.segment((x - s * 1.6, yy), (x + s * 1.6, yy), width=0.8)


def warning(c, x, y, s=0.26):
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, rungs, "1", ["The tour", "of sizes"]),
    (3.0, times_ten, "2", ["Powers", "of ten"]),
    (5.0, cell_icon, "3", ["How big is", "a cell?"]),
    (7.0, ruler, "4", ["Read a size", "off a picture"]),
    (9.0, wide_rungs, "5", ["Sizes across", "scales"]),
    (11.0, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-01-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, the tour of sizes, a"
            " little ladder. Two, powers of ten, the mark times ten. Three, how big is a cell, a round cell with a"
            " nucleus. Four, read a size off a picture, a short ruler. Five, sizes across scales, a tall ladder. Six,"
            " wrong ideas to watch for, a warning triangle. The first four build the method; the last two put the"
            " whole ladder together and clear up the common mistakes.")
def chapter_map(c):
    c.path([(0.4, 0), (11.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
