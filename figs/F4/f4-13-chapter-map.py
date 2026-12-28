"""F4, Chapter 13, fig:chapter-map. The path of the chapter: why not many t tests, between and within, the F
statistic, the degrees of freedom and the p value, and what comes after a significant result.
"""

from _f4_13 import CODE, f_pdf, w  # noqa: F401
from _f4_page import area
from _f4_page import chapter_map as draw_map
from bhb.figlib import figure
from bhb.figlib import physics as ph

SIZE = (w(0.9), 1.52)


def tests_icon(c, x, y):
    dots = [(x - 0.13, y - 0.13), (x + 0.13, y - 0.13), (x + 0.13, y + 0.13), (x - 0.13, y + 0.13)]
    for i in range(4):
        for j in range(i):
            c.segment(dots[i], dots[j], color="accent", width=0.8)
    for p in dots:
        c.point(p, r=1.7)


def split_icon(c, x, y):
    for x0, y0 in ((x - 0.11, y - 0.07), (x + 0.11, y + 0.07)):
        c.segment((x0 - 0.08, y0), (x0 + 0.08, y0), color="accent", width=1.2)
        for dx, dy in ((-0.04, -0.055), (0.0, 0.0), (0.04, 0.055)):
            c.point((x0 + dx, y0 + dy), r=1.2)


def ratio_icon(c, x, y):
    c.segment((x - 0.16, y), (x + 0.16, y), width=1.2)
    c.point((x, y + 0.1), r=1.7)
    c.point((x, y - 0.1), r=1.7)


def curve_icon(c, x, y):
    f = ph.Frame(c, (0, 5), (0, 0.8), box=(x - 0.2, y - 0.12, x + 0.2, y + 0.18))
    pdf = f_pdf(3, 16)
    c.region(area(f, pdf, 2.4, 5), k=0.4)
    c.segment(f(0, 0), f(5, 0), color="muted", width=0.7)
    c.curve(f.fn(pdf, 0, 5), width=1.0)


def sign_icon(c, x, y):
    c.segment((x, y - 0.19), (x, y + 0.2), width=1.2)
    for s, y0 in ((1, y + 0.05), (-1, y - 0.08)):
        c.polygon([(x - 0.06 * s, y0), (x + 0.12 * s, y0), (x + 0.18 * s, y0 + 0.05), (x + 0.12 * s, y0 + 0.1),
                   (x - 0.06 * s, y0 + 0.1)], color="accent", width=0.9, fill="white")


STOPS = [
    (tests_icon, ["Why not", "many t tests"]),
    (split_icon, ["Between", "and within"]),
    (ratio_icon, ["The F", "statistic"]),
    (curve_icon, ["Degrees of freedom", "and the p value"]),
    (sign_icon, ["After a", "significant", "result"]),
]


@figure("f4-13-chapter-map", size=SIZE,
        alt="A path with five stops, left to right, each with a number and a small icon. One, why not many t tests,"
            " four points joined two by two with six lines. Two, between and within, two small bunches of points, each"
            " with a line at its mean, at different heights. Three, the F statistic, a fraction bar with a dot above"
            " and a dot below. Four, degrees of freedom and the p value, a right-skewed curve."
            " Five, after a significant result, a signpost with two arrows. The first stop sets the problem, the"
            " middle three build the test, and the last says what comes after.")
def chapter_map(c):
    draw_map(c, *SIZE, STOPS)
