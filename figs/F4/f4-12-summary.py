"""F4, Chapter 12, fig:summary. The method for counts on one picture. A count becomes a proportion with a standard
error; observed against expected counts, from a ratio or a table, make the chi-square statistic; the statistic reads
as a p value; and a thin cell sends you to the exact test.
"""

from _f4_12 import CODE, vbar, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the method for counts. On the left, one count becomes a proportion with a standard error"
       " bar. In the middle, two paired bars of observed against expected feed into the chi-square sum, written as"
       " the sum of squared gaps over expected. On the right, a two by two table feeds the same chi-square sum, with"
       " a note that the expected counts come from the margins. An arrow from the chi-square sum points to a"
       " chi-square curve with its tail shaded, labelled p value. A small flag at the bottom reads if any expected"
       " count is below five, use the exact test. A banner across the top reads compare what you saw against what no"
       " effect would give.")

CURVE = [(7.4, 1.95), (7.8, 1.55), (8.3, 1.25), (8.9, 1.08), (9.6, 1.0)]
YB = 0.85


@figure("f4-12-summary", size=(w(0.9), 3.3), aspect="auto", alt=ALT)
def summary(c):
    c.text((5.0, 3.5), "compare what you saw against what no effect would give", pos="center", size="footnotesize")

    # left: a count becomes a proportion with a standard error
    for dx, dy in [(-0.12, 0.0), (0.0, 0.12), (0.12, 0.0), (0.0, -0.12), (0.0, 0.0)]:
        c.point((1.0 + dx, 2.7 + dy), r=1.1)
    c.path([(0.6, 2.2), (0.6, 1.7)], color="muted", width=1.0, arrow="->")
    c.segment((1.0, 1.1), (1.0, 1.7), color="ink", width=1.2)
    for yy in (1.1, 1.7):
        c.segment((0.82, yy), (1.18, yy), color="ink", width=1.0)
    c.point((1.0, 1.4), r=2.0, color="accent")
    c.text((1.0, 0.95), "proportion", pos="below", size="scriptsize")

    # middle top: paired bars
    vbar(c, 3.1, 2.3, 0.6, 0.12, fill=tint("accent", 0.55))
    vbar(c, 3.4, 2.3, 0.56, 0.12, fill=tint("ink", 0.9))
    c.text((3.25, 3.0), "observed, expected", pos="center", size="scriptsize")

    # right top: a two by two table
    c.rounded_rect(5.3, 2.0, 6.3, 2.8, 0.02, color="ink", width=0.9)
    c.segment((5.8, 2.0), (5.8, 2.8), color="ink", width=0.8)
    c.segment((5.3, 2.4), (6.3, 2.4), color="ink", width=0.8)
    c.text((5.8, 1.75), "table, margins", pos="below", size="scriptsize")

    # both feed the chi-square sum
    c.path([(3.25, 1.9), (4.3, 1.5)], color="muted", width=1.0, arrow="->")
    c.path([(5.8, 1.9), (4.9, 1.5)], color="muted", width=1.0, arrow="->")
    c.text((4.5, 1.25), r"$\chi^2 = \sum \frac{(O-E)^2}{E}$", pos="center", size="footnotesize")

    # the statistic reads as a p value off the curve
    c.path([(6.0, 1.25), (7.1, 1.4)], color="muted", width=1.0, arrow="->")
    c.segment((7.2, YB), (9.7, YB), color="mutedtext", width=0.9)
    c.spline(CURVE, color="ink", width=1.1)
    c.polygon([(8.6, YB), (8.6, 1.12), (8.9, 1.08), (9.3, 1.03), (9.6, 1.0), (9.6, YB)],
              color="accent", width=0.0, fill=tint("accent", 0.6))
    c.text((8.6, 1.95), "p value", pos="center", size="scriptsize", color="mutedtext")

    c.text((5.0, 0.25), "if any expected count is below five, use the exact test",
           pos="center", size="scriptsize", color="mutedtext")
