"""F4, Chapter 14, fig:chapter-map. The path of the chapter: the scatter plot, the correlation coefficient, the
least-squares line, correlation is not causation, and beyond the data.
"""

from _f4_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, the scatter plot, a cloud of"
       " points climbing to the right. Two, the correlation coefficient, a number line from minus one to one. Three,"
       " the least-squares line, a straight line through a cloud with short drop lines to the points. Four,"
       " correlation is not causation, two arrows coming from one hidden circle above. Five, beyond the data, a line"
       " that runs off the edge of its box of points into a question mark. The first stop plots the data, the middle"
       " two measure the line, and the last two warn against over-reading it.")


S = 1.6          # the icons are drawn in a circle of radius 0.33, then made this much larger


def at(x, y, pts):
    return [(x + S * dx, y + S * dy) for dx, dy in pts]


def cloud_icon(c, x, y):
    for p in at(x, y, [(-0.2, -0.15), (-0.11, -0.03), (-0.01, -0.05), (0.09, 0.09), (0.2, 0.14)]):
        c.point(p, r=1.2)


def numberline_icon(c, x, y):
    c.segment(*at(x, y, [(-0.24, 0), (0.24, 0)]), color="muted", width=1.0)
    for dx in (-0.24, 0.0, 0.24):
        c.segment(*at(x, y, [(dx, -0.05), (dx, 0.05)]), color="ink", width=0.9)
    c.point(at(x, y, [(0.14, 0)])[0], color="accent", r=1.6)


def line_icon(c, x, y):
    c.segment(*at(x, y, [(-0.25, -0.15), (0.25, 0.15)]), color="accent", width=1.1)
    for dx, gap in [(-0.17, 0.08), (-0.06, -0.08), (0.06, 0.08), (0.17, -0.08)]:
        foot, p = at(x, y, [(dx, 0.6 * dx), (dx, 0.6 * dx + gap)])
        c.segment(foot, p, color="muted", width=0.7)
        c.point(p, r=1.2)


def cause_icon(c, x, y):
    c.circle(at(x, y, [(0, 0.17)])[0], 0.07 * S, color="muted", width=0.8, fill="white")
    for side in (-1, 1):
        c.point(at(x, y, [(side * 0.17, -0.17)])[0], r=1.2)
        c.arrow(*at(x, y, [(side * 0.045, 0.09), (side * 0.145, -0.115)]), color="accent", width=0.8)


def edge_icon(c, x, y):
    (x0, y0), (x1, y1) = at(x, y, [(-0.22, -0.18), (0.03, 0.05)])
    c.rounded_rect(x0, y0, x1, y1, 0.05, color="muted", width=0.7)
    for p in at(x, y, [(-0.15, -0.06), (-0.07, -0.13), (-0.03, 0.01)]):
        c.point(p, r=0.9)
    c.segment(*at(x, y, [(-0.19, -0.15), (0.03, 0.0)]), color="accent", width=1.1)
    c.segment(*at(x, y, [(0.03, 0.0), (0.16, 0.0886)]), color="accent", width=1.1, dash="densely dashed")
    c.text(at(x, y, [(0.2, 0.15)])[0], "?", pos="center", color="mutedtext")


STOPS = [
    (1.0, cloud_icon, "1", ["The scatter", "plot"]),
    (3.0, numberline_icon, "2", ["The correlation", "coefficient"]),
    (5.0, line_icon, "3", ["The least-", "squares line"]),
    (7.0, cause_icon, "4", ["Correlation is", "not causation"]),
    (9.0, edge_icon, "5", ["Beyond", "the data"]),
]


@figure("f4-14-chapter-map", size=(w(0.9), 2.1), alt=ALT)
def chapter_map(c):
    c.path([(0.2, 0), (9.8, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 1.12), 0.33 * S, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 1.12)
        c.text((x, 0.1), num, pos="above", size="footnotesize", color="mutedtext")
        for k, words in enumerate(title):
            c.text((x, -0.12 - 0.34 * k), words, pos="below", size="footnotesize")
