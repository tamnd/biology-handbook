"""F4, Chapter 12, fig:summary. The method for counts on one picture. A count becomes a proportion with a standard
error; observed against expected counts, from a ratio or a table, make the chi-square statistic; the statistic reads
as a p value; and a thin cell sends you to the exact test. The curve is the true density for one degree of freedom.
"""

from _f4_12 import CODE, chi2_pdf, vbar, w  # noqa: F401
from _f4_page import area, page
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

SIZE = (w(0.9), 3.1)
ALT = ("A single picture of the method for counts. On the left, one count becomes a proportion with a standard error"
       " bar. In the middle, two paired bars of observed against expected feed into the chi-square sum, written as"
       " the sum of squared gaps over expected. On the right, a two by two table with its margins shaded feeds the"
       " same chi-square sum, because the expected counts come from the margins. An arrow from the chi-square sum"
       " points to a chi-square curve with its tail shaded, labelled p value. A note at the bottom reads if any"
       " expected count is below five, use the exact test. A heading across the top reads compare what you saw"
       " against what no effect would give.")


@figure("f4-12-summary", size=SIZE, alt=ALT)
def summary(c):
    wid, _ = page(c, *SIZE)
    c.text((wid / 2, 2.86), "compare what you saw against what no effect would give")

    # left: a count becomes a proportion with a standard error
    x = 0.45
    for dx, dy in [(-0.1, 0.05), (0.02, 0.1), (0.1, 0.0), (-0.02, -0.09), (0.0, 0.0), (-0.11, -0.06), (0.11, 0.1)]:
        c.point((x + dx, 2.2 + dy), r=1.4)
    c.arrow((x, 2.0), (x, 1.66), color="muted")
    c.segment((x, 1.06), (x, 1.54), width=1.2)
    for y in (1.06, 1.54):
        c.segment((x - 0.09, y), (x + 0.09, y), width=1.2)
    c.point((x, 1.3), r=2.4, color="accent")
    c.text((x, 0.9), "proportion")

    # middle: paired bars
    c.text((1.75, 2.52), "observed, expected")
    vbar(c, 1.64, 1.88, 0.5, 0.09, fill=tint("accent", 0.55))
    vbar(c, 1.86, 1.88, 0.42, 0.09, fill=tint("ink", 0.9))

    # right: a two by two table with its margins
    c.text((3.45, 2.52), "table, margins")
    cw, ch, x0, y0 = 0.22, 0.165, 3.12, 1.88
    for i in range(3):
        for j in range(3):
            c.rounded_rect(x0 + cw * i, y0 + ch * j, x0 + cw * (i + 1), y0 + ch * (j + 1), 0.0, width=0.8,
                           fill=tint("accent", 0.8) if i == 2 or j == 0 else None)

    # both feed the chi-square sum
    c.arrow((1.8, 1.8), (2.15, 1.52), color="muted")
    c.arrow((3.4, 1.8), (3.05, 1.52), color="muted")
    c.text((2.6, 1.3), r"$\chi^2 = \sum \frac{(O-E)^2}{E}$", size="normalsize")

    # the statistic reads as a p value off the curve
    c.arrow((3.02, 1.12), (3.4, 0.9), color="muted")
    f = ph.Frame(c, (0, 8), (0, 0.5), box=(3.5, 0.5, 4.55, 1.35))
    c.segment(f(0, 0), f(8, 0), color="mutedtext", width=0.9)
    c.region(area(f, chi2_pdf, 3, 8), k=0.5)
    c.curve(f.fn(chi2_pdf, 0.45, 8), color="ink")
    c.text((4.22, 0.86), "p value", color="accent")

    c.text((wid / 2, 0.14), "if any expected count is below five, use the exact test", color="muted")
