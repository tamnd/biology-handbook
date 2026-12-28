"""F4, Chapter 13, fig:summary. The chapter on one picture: drop the web of many t tests, run one analysis of
variance that weighs the between-group spread against the within-group spread, then read F through its degrees of
freedom to a p value.
"""

from _f4_13 import CODE, w  # noqa: F401
from _f4_page import page
from bhb.figlib import figure, tint

SIZE = (w(0.9), 3.1)
ALT = ("A single picture of the method. On the left a web of six lines joining four points, marked many t tests, is"
       " crossed out, with a note that the false-alarm chance climbs. An arrow points right to one box marked"
       " analysis of variance. In the box stand two tight groups of points, each with a line at its mean. A bracket"
       " marks the wide gap between the two means as between, a smaller bracket marks the spread of one group as"
       " within, and beside them stands the fraction F equals between over within. Below the box a short path reads"
       " F, then degrees of freedom, then a p value. A heading across the top reads one test for the one question.")


@figure("f4-13-summary", size=SIZE, alt=ALT)
def summary(c):
    wid, _ = page(c, *SIZE)
    c.text((wid / 2, 2.88), "one test for the one question")

    # the web of many t tests, crossed out
    x, y, s = 0.55, 1.95, 0.3
    dots = [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)]
    for i in range(4):
        for j in range(i):
            c.segment(dots[i], dots[j], color="muted", width=0.8)
    for p in dots:
        c.point(p, r=2.2)
    for d in (1, -1):
        c.segment((x - 0.47, y - 0.2 * d), (x + 0.47, y + 0.2 * d), color="accent", width=1.8)
    c.text((x, 1.42), "many t tests", color="muted")
    c.text((x, 1.25), "the chance climbs", color="muted")

    c.arrow((1.12, y), (1.46, y), color="muted", width=1.1)

    # the one box: analysis of variance
    c.rounded_rect(1.58, 0.72, wid - 0.02, 2.66, 0.06, color="muted", width=1.0, fill=tint("ink", 0.97))
    c.text(((1.58 + wid) / 2, 2.49), "analysis of variance")
    low, high, spread = 1.12, 1.92, (-0.16, -0.08, 0.0, 0.08, 0.16)
    for x0, mean in ((2.52, low), (3.02, high)):
        c.segment((x0 - 0.17, mean), (x0 + 0.17, mean), color="accent", width=1.5)
        for dx, dy in zip((-0.05, 0.07, -0.02, 0.05, -0.06), spread, strict=True):
            c.point((x0 + dx, mean + dy), r=1.8)
    c.helper((2.3, high), (2.82, high))
    c.brace((2.3, low), (2.3, high), "")
    c.text((2.22, (low + high) / 2), "between", pos="left")
    c.brace((2.76, low + 0.18), (2.76, low - 0.18), "")
    c.text((2.84, low), "within", pos="right")
    c.text((3.98, 1.6), r"$F = \frac{\text{between}}{\text{within}}$", size="normalsize", math=True)

    # the path from F to a p value
    c.text((1.75, 0.4), "F", color="muted")
    c.arrow((1.87, 0.4), (2.17, 0.4), color="muted")
    c.text((2.8, 0.4), "degrees of freedom", color="muted")
    c.arrow((3.43, 0.4), (3.73, 0.4), color="muted")
    c.text((4.12, 0.4), "p value", color="muted")
