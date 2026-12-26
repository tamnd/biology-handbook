"""F4, Chapter 8, fig:chapter-map. The path of the chapter: from the two kinds of spread, through the standard error

and the confidence interval, to what the interval means and the rule that every error bar says what it is.
"""

from _f4_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def two_curves(c, x, y):
    c.spline([(x - 0.22, y - 0.12), (x - 0.1, y + 0.16), (x + 0.02, y - 0.12)], width=0.8)
    c.spline([(x - 0.02, y - 0.12), (x + 0.1, y + 0.22), (x + 0.22, y - 0.12)], width=0.9)


def shrinking(c, x, y):
    c.segment((x - 0.22, y - 0.14), (x + 0.22, y - 0.14), width=0.8)
    for dx, h in ((-0.16, 0.26), (0.0, 0.16), (0.16, 0.08)):
        c.segment((x + dx, y - 0.14), (x + dx, y - 0.14 + h), color="accent", width=0.9)


def bracket_mean(c, x, y):
    c.point((x, y), color="ink", r=1.8)
    c.segment((x - 0.2, y - 0.12), (x - 0.2, y + 0.12), width=0.9)
    c.segment((x + 0.2, y - 0.12), (x + 0.2, y + 0.12), width=0.9)
    c.segment((x - 0.2, y), (x + 0.2, y), width=0.7)


def brackets_miss(c, x, y):
    c.segment((x, y - 0.18), (x, y + 0.18), color="mutedtext", width=0.8, dash="dashed")
    for dy, col in ((0.1, "ink"), (-0.1, "accent")):
        off = 0.0 if col == "ink" else 0.16
        c.segment((x - 0.16 + off, y + dy), (x + 0.16 + off, y + dy), color=col, width=0.9)


def se_tag(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.12, x + 0.22, y + 0.12, 0.04, width=0.8)
    c.text((x, y), "SE", pos="center", size="scriptsize")


STOPS = [
    (1.0, two_curves, "1", ["Two kinds", "of spread"]),
    (3.0, shrinking, "2", ["The standard", "error"]),
    (5.0, bracket_mean, "3", ["The confidence", "interval"]),
    (7.0, brackets_miss, "4", ["What the", "interval means"]),
    (9.0, se_tag, "5", ["Name every", "error bar"]),
]


@figure("f4-08-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, two kinds of spread, a"
            " wide curve beside a narrow one. Two, the standard error, a narrow curve shrinking as a stack of samples"
            " grows. Three, the confidence interval, a mean with a bracket either side. Four, what the interval"
            " means, a row of brackets with one missing the true line. Five, every error bar says what it is, a bar"
            " with a tag that reads SE. The first stop separates the two spreads, the next two build the tools, and"
            " the last two guard against misreading them.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
