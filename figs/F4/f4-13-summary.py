"""F4, Chapter 13, fig:summary. The chapter on one picture: drop the web of many t tests, run one analysis of
variance that weighs the between-group spread against the within-group spread, then read F through its degrees of
freedom to a p value.
"""

from _f4_13 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the method. On the left a web of lines joining four points, marked many t tests, is"
       " crossed through, with a note that the false-alarm chance climbs. An arrow points right to a box marked"
       " analysis of variance. Inside the box two mean lines sit far apart, marked between, beside a tight cluster of"
       " points marked within, with the fraction F equals between over within. Below the box a short path reads F,"
       " then degrees of freedom, then a p value. A banner across the top reads one test for the one question.")

NODES = [(1.0, 3.0), (2.2, 3.0), (1.0, 4.1), (2.2, 4.1)]


@figure("f4-13-summary", size=(w(0.88), 3.3), aspect="auto", alt=ALT)
def summary(c):
    c.text((5.0, 5.9), "one test for the one question", pos="center", size="footnotesize")

    # the web of many t tests, crossed out
    for i in range(len(NODES)):
        for j in range(i + 1, len(NODES)):
            c.segment(NODES[i], NODES[j], color="muted", width=0.8)
    for p in NODES:
        c.point(p, color="ink", r=1.8)
    c.segment((0.6, 2.6), (2.6, 4.5), color="accent", width=1.4)
    c.text((1.6, 2.3), "many t tests", pos="below", size="scriptsize", color="mutedtext")
    c.text((1.6, 1.9), "the chance climbs", pos="below", size="scriptsize", color="mutedtext")

    c.path([(3.0, 3.5), (3.9, 3.5)], color="muted", width=1.1, arrow="->")

    # the one box: analysis of variance
    c.rounded_rect(4.2, 1.7, 9.7, 5.2, 0.12, color="muted", width=1.0, fill=tint("ink", 0.97))
    c.text((6.95, 4.8), "analysis of variance", pos="center", size="footnotesize")
    c.segment((4.8, 2.5), (5.6, 2.5), color="accent", width=1.3)
    c.segment((4.8, 4.1), (5.6, 4.1), color="accent", width=1.3)
    c.text((5.2, 3.3), "between", pos="center", size="scriptsize", color="mutedtext")
    for dy in (-0.18, 0.0, 0.18):
        c.point((6.7, 3.3 + dy), color="ink", r=1.2)
    c.text((6.7, 2.5), "within", pos="center", size="scriptsize", color="mutedtext")
    c.label((8.5, 3.4), r"F = \frac{\text{between}}{\text{within}}", pos="center", size="footnotesize")

    # the path from F to a p value
    c.text((5.0, 1.0), "F", pos="center", size="scriptsize", color="mutedtext")
    c.path([(5.3, 1.0), (6.0, 1.0)], color="muted", width=0.9, arrow="->")
    c.text((7.0, 1.0), "degrees of freedom", pos="center", size="scriptsize", color="mutedtext")
    c.path([(8.0, 1.0), (8.7, 1.0)], color="muted", width=0.9, arrow="->")
    c.text((9.2, 1.0), "p value", pos="center", size="scriptsize", color="mutedtext")
