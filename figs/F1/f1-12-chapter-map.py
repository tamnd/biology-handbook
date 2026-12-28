"""F1, Chapter 12, fig:chapter-map. The path of the chapter: from the two-day question and the arithmetic of
doubling, through the headline sum of 132 doublings, to why it never happens, the doubling time and rate, and the
wrong ideas to watch for.
"""

from _f1_12 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def q_cell_globe(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.9, y - s * 0.25, x - s * 0.1, y + s * 0.25, s * 0.25, width=0.9)
    c.circle((x + s * 0.6, y), s * 0.5, width=0.9)


def two_cells(c, x, y, s=0.16):
    for dy in (-0.32, 0.32):
        c.circle((x - s * 0.72, y + s * dy), s * 0.22, width=0.9)
    c.segment((x - s * 0.35, y), (x + s * 0.05, y), color="muted", width=0.8, arrow="->")
    for dy in (-0.32, 0.32):
        for dx in (0.38, 0.86):
            c.circle((x + s * dx, y + s * dy), s * 0.22, width=0.9)


def ladder(c, x, y, s=0.16):
    for k, dx in enumerate((-0.8, -0.3, 0.2, 0.7)):
        c.path([(x + s * dx, y - s * 0.7), (x + s * dx, y - s * 0.7 + s * (0.5 + 0.3 * k))], width=0.9, arrow="->")


def flask_line(c, x, y, s=0.16):
    fx = x - s * 0.3
    c.path([(fx - s * 0.18, y + s * 0.8), (fx - s * 0.18, y + s * 0.2), (fx - s * 0.6, y - s * 0.65),
            (fx + s * 0.6, y - s * 0.65), (fx + s * 0.18, y + s * 0.2), (fx + s * 0.18, y + s * 0.8)], width=0.9)
    c.segment((fx - s * 0.43, y - s * 0.3), (fx + s * 0.43, y - s * 0.3), color="muted", width=0.8)
    c.path([(x + s * 0.65, y + s * 0.45), (x + s * 0.98, y - s * 0.1), (x + s * 0.32, y - s * 0.1)], width=0.9,
           closed=True)
    c.segment((x + s * 0.65, y + s * 0.25), (x + s * 0.65, y + s * 0.02), width=0.8)


def clock_curve(c, x, y, s=0.16):
    c.circle((x - s * 0.5, y), s * 0.42, width=0.9)
    c.segment((x - s * 0.5, y), (x - s * 0.5, y + s * 0.3), width=0.7)
    c.segment((x - s * 0.5, y), (x - s * 0.28, y), width=0.7)
    c.spline([(x + s * 0.1, y - s * 0.55), (x + s * 0.5, y - s * 0.4), (x + s * 0.75, y), (x + s * 0.88, y + s * 0.6)],
             color="muted", width=0.9)


STOPS = [
    (q_cell_globe, ["The two-day", "question"]),
    (two_cells, ["What doubling", "means"]),
    (ladder, ["The 132", "doublings"]),
    (flask_line, ["Why it never", "happens"]),
    (clock_curve, ["Doubling time", "and rate"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-12-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the two-day question, a bacterium beside a globe. Two, what doubling means, two cells"
            " splitting into four. Three, the 132 doublings, a tall ladder of arrows. Four, why it never"
            " happens, a flask with a level line and a warning. Five, doubling time and rate, a clock with a"
            " curve. Six, wrong ideas to watch for, a warning triangle. The first three build the runaway sum,"
            " the fourth stops it, and the last two give the tools and the cautions.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.215)
