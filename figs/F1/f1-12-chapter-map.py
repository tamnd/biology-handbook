"""F1, Chapter 12, fig:chapter-map. The path of the chapter: from the two-day question and the arithmetic of

doubling, through the headline sum of 132 doublings, to why it never happens, the doubling time and rate, and the
wrong ideas to watch for.
"""

from _f1_12 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def q_cell_globe(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.9, y - s * 0.25, x - s * 0.1, y + s * 0.25, s * 0.25, width=0.9)
    c.circle((x + s * 0.6, y), s * 0.5, width=0.9)


def two_cells(c, x, y, s=0.16):
    c.circle((x - s * 0.5, y), s * 0.45, width=0.9)
    c.circle((x + s * 0.5, y), s * 0.45, width=0.9)
    c.segment((x, y - s * 0.6), (x, y + s * 0.6), color="muted", width=0.7)


def ladder(c, x, y, s=0.16):
    for k, dx in enumerate((-0.8, -0.3, 0.2, 0.7)):
        c.path([(x + s * dx, y - s * 0.7), (x + s * dx, y - s * 0.7 + s * (0.5 + 0.3 * k))], width=0.9, arrow="->")


def flask_line(c, x, y, s=0.16):
    c.path([(x - s * 0.2, y + s * 0.8), (x - s * 0.7, y - s * 0.6), (x + s * 0.7, y - s * 0.6),
            (x + s * 0.2, y + s * 0.8)], width=0.9)
    c.segment((x - s * 0.45, y - s * 0.05), (x + s * 0.45, y - s * 0.05), color="muted", width=0.7)


def clock_curve(c, x, y, s=0.16):
    c.circle((x - s * 0.4, y), s * 0.45, width=0.9)
    c.segment((x - s * 0.4, y), (x - s * 0.4, y + s * 0.3), width=0.7)
    c.segment((x - s * 0.4, y), (x - s * 0.15, y), width=0.7)
    c.path([(x + s * 0.1, y - s * 0.5), (x + s * 0.5, y - s * 0.3), (x + s * 0.8, y + s * 0.6)],
           color="muted", width=0.9)


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, q_cell_globe, "1", ["The two-day", "question"]),
    (3.3, two_cells, "2", ["What doubling", "means"]),
    (5.6, ladder, "3", ["The 132", "doublings"]),
    (7.9, flask_line, "4", ["Why it never", "happens"]),
    (10.2, clock_curve, "5", ["Doubling time", "and rate"]),
    (12.5, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-12-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, the two-day question,"
            " a cell beside a globe. Two, what doubling means, two cells splitting. Three, the 132 doublings, a"
            " ladder of rising arrows. Four, why it never happens, a flask with a level line. Five, doubling time"
            " and rate, a clock beside a rising curve. Six, wrong ideas to watch for, a warning triangle. The first"
            " three build the runaway sum, the fourth stops it, and the last two give the tools and the cautions.")
def chapter_map(c):
    c.path([(0.4, 0), (13.1, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
