"""F1, Chapter 15, fig:chapter-map. The path of the chapter: from the log-log line and its slope, through the rate
against mass, the three-quarter slope and the two-thirds debate, to the pace of life and the wrong ideas to watch for.
"""

from _f1_15 import heart, w
from _f1_map import path_map, warning
from bhb.figlib import figure


def axes_icon(c, x, y, s=0.16):
    c.segment((x - 0.3, y - 0.22), (x - 0.3, y + 0.28), color="ink", width=0.9)
    c.segment((x - 0.3, y - 0.22), (x + 0.3, y - 0.22), color="ink", width=0.9)
    c.path([(x - 0.28, y - 0.14), (x + 0.28, y + 0.24)], color="ink", width=1.0)


def rising_dot(c, x, y, s=0.16):
    c.segment((x - 0.28, y - 0.2), (x + 0.28, y + 0.24), color="muted", width=0.8)
    c.point((x - 0.12, y - 0.02), color="ink", r=1.6)
    c.point((x + 0.16, y + 0.16), color="ink", r=2.4)


def slope_icon(c, x, y, s=0.16):
    c.path([(x - 0.32, y - 0.16), (x + 0.2, y + 0.23)], color="ink", width=1.1)
    c.text((x + 0.15, y - 0.12), "3/4", size="footnotesize", color="mutedtext")


def split_icon(c, x, y, s=0.16):
    c.path([(x - 0.3, y - 0.05), (x + 0.3, y + 0.28)], color="ink", width=1.0)
    c.path([(x - 0.3, y - 0.05), (x + 0.3, y - 0.02)], color="muted", width=1.0)


def pace_icon(c, x, y, s=0.16):
    heart(c, x - 0.17, y, s=0.52)
    c.circle((x + 0.19, y), 0.16, color="ink", width=0.9, fill="white")
    c.segment((x + 0.19, y), (x + 0.19, y + 0.12), color="ink", width=0.8)
    c.segment((x + 0.19, y), (x + 0.28, y), color="ink", width=0.8)


STOPS = [
    (axes_icon, ["Reading a", "log-log line"]),
    (rising_dot, ["The rate", "against mass"]),
    (slope_icon, ["The three-", "quarter slope"]),
    (split_icon, ["The two-", "thirds debate"]),
    (pace_icon, ["The pace", "of life"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-15-chapter-map", size=(w(0.95), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, reading a log-log line, two sloping axes with a straight line. Two, the rate against"
            " mass, a dot climbing with size. Three, the three-quarter slope, a line marked three over four."
            " Four, the two-thirds debate, two lines splitting apart. Five, the pace of life, a heart and a"
            " clock. Six, wrong ideas to watch for, a warning triangle. The first stop gives the tool, the next"
            " three read and weigh the slope, the fifth reads the pace, and the last gives the cautions.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.42)
