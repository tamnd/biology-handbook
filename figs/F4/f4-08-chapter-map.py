"""F4, Chapter 8, fig:chapter-map. The path of the chapter: from the two kinds of spread, through the standard error

and the confidence interval, to what the interval means and the rule that every error bar says what it is.
"""

from _f4_08 import CODE, bell, interval, stop_path, w  # noqa: F401
from bhb.figlib import figure


def two_curves(c, x, y):
    c.segment((x - 0.27, y - 0.14), (x + 0.27, y - 0.14), color="mutedtext", width=0.7)
    c.path(bell(x - 0.06, 0.13, 0.08, base=y - 0.14, x0=x - 0.27, x1=x + 0.17, n=40), width=1.0)
    c.path(bell(x + 0.16, 0.3, 0.025, base=y - 0.14, x0=x + 0.07, x1=x + 0.25, n=40), color="accent", width=1.0)


def shrinking(c, x, y):
    for dx, sigma, n in ((-0.16, 0.036, 1), (0.0, 0.025, 2), (0.14, 0.015, 4)):
        c.path(bell(x + dx, 0.0033 / sigma, sigma, base=y - 0.03, x0=x + dx - 3 * sigma, x1=x + dx + 3 * sigma, n=30),
               color="accent", width=1.0)
        for j in range(n):
            c.point((x + dx, y - 0.21 + 0.045 * j), color="ink", r=1.1)


def bracket_mean(c, x, y):
    interval(c, x, y, 0.2, cap=0.1)


def brackets_miss(c, x, y):
    c.segment((x, y - 0.24), (x, y + 0.24), color="mutedtext", width=0.8, dash="dashed")
    for dy, off, col in ((0.15, -0.04, "ink"), (0.05, 0.05, "ink"), (-0.05, 0.14, "accent"), (-0.15, -0.02, "ink")):
        interval(c, x + off, y + dy, 0.1, cap=0.025, color=col, width=1.0, r=0)


def se_tag(c, x, y):
    for dy in (-0.17, 0.17):
        c.segment((x - 0.19, y + dy), (x - 0.09, y + dy), width=1.1)
    c.segment((x - 0.14, y - 0.17), (x - 0.14, y + 0.17), width=1.1)
    c.point((x - 0.14, y), r=1.8)
    c.rounded_rect(x - 0.03, y - 0.09, x + 0.25, y + 0.09, 0.03, color="accent", width=0.9)
    c.text((x + 0.11, y), "SE", pos="center", size="scriptsize")


STOPS = [
    (two_curves, "1", ["Two kinds", "of spread"]),
    (shrinking, "2", ["The standard", "error"]),
    (bracket_mean, "3", ["The confidence", "interval"]),
    (brackets_miss, "4", ["What the", "interval means"]),
    (se_tag, "5", ["Name every", "error bar"]),
]


@figure("f4-08-chapter-map", size=(w(0.9), 2.1),
        alt="A path with five stops, left to right, each with a number and a small icon. One, two kinds of spread, a"
            " wide curve beside a narrow one. Two, the standard error, a curve that narrows as a stack of samples"
            " grows. Three, the confidence interval, a mean with a bracket either side. Four, what the interval means,"
            " a row of brackets with one missing the true line. Five, every error bar says what it is, a bar with a tag"
            " that reads SE. The first stop separates the two spreads, the next two build the tools, and the last two"
            " guard against misreading them.")
def chapter_map(c):
    stop_path(c, STOPS)
