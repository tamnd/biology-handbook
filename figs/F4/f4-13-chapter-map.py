"""F4, Chapter 13, fig:chapter-map. The path of the chapter: why not many t tests, between and within, the F
statistic, the degrees of freedom and the p value, and what comes after a significant result.
"""

from _f4_13 import CODE, f_pdf, w  # noqa: F401
from bhb.figlib import figure, tint

F = f_pdf(3, 16)


def tests_icon(c, x, y):
    c.point((x - 0.2, y + 0.1), r=1.1)
    c.point((x + 0.2, y + 0.1), r=1.1)
    c.path([(x - 0.2, y + 0.1), (x - 0.02, y - 0.12), (x + 0.1, y + 0.06), (x + 0.2, y + 0.1)],
           color="accent", width=0.9)


def split_icon(c, x, y):
    for dx in (-0.02, 0.0, 0.02):
        c.point((x - 0.22 + dx * 3, y - 0.02 + dx), r=0.9)
    for dx in (-0.02, 0.0, 0.02):
        c.point((x + 0.22 + dx * 3, y + 0.08 + dx), r=0.9)
    c.segment((x - 0.3, y - 0.02), (x - 0.12, y - 0.02), color="accent", width=1.0)
    c.segment((x + 0.12, y + 0.08), (x + 0.3, y + 0.08), color="accent", width=1.0)


def ratio_icon(c, x, y):
    c.segment((x - 0.2, y), (x + 0.2, y), width=1.2)
    c.point((x, y + 0.13), r=1.0)
    c.point((x, y - 0.13), r=1.0)


def curve_icon(c, x, y):
    pts = [(x - 0.26 + 0.52 * i / 24, y - 0.16 + 0.42 * F(0.05 + 5.8 * i / 24)) for i in range(25)]
    c.curve(pts, color="accent", width=0.9)
    c.segment((x - 0.28, y - 0.16), (x + 0.28, y - 0.16), color="muted", width=0.7)


def sign_icon(c, x, y):
    c.segment((x, y - 0.16), (x, y + 0.16), width=1.0)
    c.path([(x, y + 0.1), (x + 0.26, y + 0.1), (x + 0.18, y + 0.02), (x + 0.26, y - 0.06), (x, y - 0.06)],
           color="accent", width=0.9)


STOPS = [
    (1.0, tests_icon, "1", ["Why not", "many t tests"]),
    (3.0, split_icon, "2", ["Between", "and within"]),
    (5.0, ratio_icon, "3", ["The F", "statistic"]),
    (7.0, curve_icon, "4", ["Degrees of freedom", "and the p value"]),
    (9.0, sign_icon, "5", ["After a", "significant result"]),
]


@figure("f4-13-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, why not many t tests,"
            " two points joined by a jagged line. Two, between and within, two small bunches of points with a gap"
            " between them. Three, the F statistic, a fraction bar with a dot above and a dot below. Four, degrees of"
            " freedom and the p value, a right-skewed curve. Five, after a significant result, a signpost. The first"
            " stop sets the problem, the middle three build the test, and the last says what comes after.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
