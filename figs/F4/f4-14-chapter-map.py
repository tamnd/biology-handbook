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


def cloud_icon(c, x, y):
    for dx, dy in [(-0.22, -0.14), (-0.08, -0.04), (0.04, 0.02), (0.14, 0.1), (0.24, 0.16)]:
        c.point((x + dx, y + dy), r=1.0)


def numberline_icon(c, x, y):
    c.segment((x - 0.28, y), (x + 0.28, y), color="muted", width=1.0)
    for dx, lab in ((-0.28, None), (0.0, None), (0.28, None)):
        c.segment((x + dx, y - 0.05), (x + dx, y + 0.05), color="ink", width=0.9)
    c.point((x + 0.12, y), color="accent", r=1.0)


def line_icon(c, x, y):
    pts = [(-0.24, -0.16), (-0.1, -0.02), (0.08, 0.08), (0.22, 0.18)]
    c.segment((x - 0.28, y - 0.18), (x + 0.28, y + 0.2), color="accent", width=1.0)
    for dx, dy in pts:
        c.point((x + dx, y + dy + 0.04), r=0.9)
        c.segment((x + dx, y + dy + 0.04), (x + dx, y + dy), color="muted", width=0.6)


def cause_icon(c, x, y):
    c.circle((x, y + 0.2), 0.08, color="muted", width=0.8, fill=tint("ink", 0.95))
    c.point((x - 0.2, y - 0.16), r=1.0)
    c.point((x + 0.2, y - 0.16), r=1.0)
    c.arrow((x - 0.04, y + 0.12), (x - 0.18, y - 0.08), color="accent", width=0.8)
    c.arrow((x + 0.04, y + 0.12), (x + 0.18, y - 0.08), color="accent", width=0.8)


def edge_icon(c, x, y):
    c.rounded_rect(x - 0.28, y - 0.18, x + 0.1, y + 0.12, 0.05, color="muted", width=0.7)
    c.segment((x - 0.24, y - 0.12), (x + 0.26, y + 0.18), color="accent", width=1.0, dash="dashed")
    c.text((x + 0.3, y + 0.14), "?", pos="center", size="scriptsize", color="mutedtext")


STOPS = [
    (1.0, cloud_icon, "1", ["The scatter", "plot"]),
    (3.0, numberline_icon, "2", ["The correlation", "coefficient"]),
    (5.0, line_icon, "3", ["The least-", "squares line"]),
    (7.0, cause_icon, "4", ["Correlation is", "not causation"]),
    (9.0, edge_icon, "5", ["Beyond", "the data"]),
]


@figure("f4-14-chapter-map", size=(w(0.9), 2.1), aspect="auto", alt=ALT)
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, l_ in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), l_, pos="below", size="footnotesize")
