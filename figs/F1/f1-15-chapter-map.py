"""F1, Chapter 15, fig:chapter-map. The path of the chapter: from the log-log line and its slope, through the rate

against mass, the three-quarter slope and the two-thirds debate, to the pace of life and the wrong ideas to watch for.
"""

from _f1_15 import CODE, heart, warning, w  # noqa: F401
from bhb.figlib import figure, tint


def axes_icon(c, x, y, s=0.16):
    c.segment((x - 0.3, y - 0.22), (x - 0.3, y + 0.28), color="ink", width=0.9)
    c.segment((x - 0.3, y - 0.22), (x + 0.3, y - 0.22), color="ink", width=0.9)
    c.path([(x - 0.28, y - 0.14), (x + 0.28, y + 0.24)], color="ink", width=1.0)


def rising_dot(c, x, y, s=0.16):
    c.segment((x - 0.28, y - 0.2), (x + 0.28, y + 0.24), color="muted", width=0.8)
    c.point((x - 0.12, y - 0.02), color="ink", r=1.6)
    c.point((x + 0.16, y + 0.16), color="ink", r=2.4)


def slope_icon(c, x, y, s=0.16):
    c.path([(x - 0.3, y - 0.2), (x + 0.3, y + 0.26)], color="ink", width=1.1)
    c.text((x - 0.02, y - 0.3), "3/4", pos="above", size="footnotesize", color="mutedtext")


def split_icon(c, x, y, s=0.16):
    c.path([(x - 0.3, y - 0.05), (x + 0.3, y + 0.28)], color="ink", width=1.0)
    c.path([(x - 0.3, y - 0.05), (x + 0.3, y - 0.02)], color="muted", width=1.0)


def pace_icon(c, x, y, s=0.16):
    heart(c, x - 0.12, y + 0.02, s=0.5)
    c.circle((x + 0.22, y), 0.17, color="ink", width=0.9, fill="white")
    c.segment((x + 0.22, y), (x + 0.22, y + 0.12), color="ink", width=0.8)
    c.segment((x + 0.22, y), (x + 0.3, y - 0.02), color="ink", width=0.8)


STOPS = [
    (1.0, axes_icon, "1", ["Reading a", "log-log line"]),
    (3.3, rising_dot, "2", ["The rate", "against mass"]),
    (5.6, slope_icon, "3", ["The three-", "quarter slope"]),
    (7.9, split_icon, "4", ["The two-", "thirds debate"]),
    (10.2, pace_icon, "5", ["The pace", "of life"]),
    (12.5, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-15-chapter-map", size=(w(0.95), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, reading a log-log"
            " line, two axes with a straight line. Two, the rate against mass, a dot climbing with size. Three, the"
            " three-quarter slope, a line marked three over four. Four, the two-thirds debate, two lines splitting"
            " apart. Five, the pace of life, a heart and a clock. Six, wrong ideas to watch for, a warning triangle."
            " The first stop gives the tool, the next three read and weigh the slope, the fifth reads the pace, and"
            " the last gives the cautions.")
def chapter_map(c):
    c.path([(0.4, 0), (13.1, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.36, color="muted", width=0.8, fill=tint("ink", 0.96))
        icon(c, x, 0.95)
        c.text((x, 0.42), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
