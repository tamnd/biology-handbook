"""F4, Chapter 12, fig:observed-expected. A pea cross against a three to one ratio. For each colour, the observed
count stands beside the count the ratio expects. The gaps are small, so the chi-square statistic is small.
"""

from _f4_12 import CODE, vbar, w  # noqa: F401
from _f4_page import page
from bhb.figlib import figure, tint

SIZE = (w(0.9), 3.0)
ALT = ("A paired bar chart for a pea cross with two groups, purple and white. In the purple group an observed bar of"
       " one hundred and eighteen stands beside an expected bar of one hundred and twenty, almost the same height. In"
       " the white group an observed bar of forty-two stands beside an expected bar of forty, again almost the same"
       " height. Below, the chi-square sum is written out as the squared purple gap over one hundred and twenty plus"
       " the squared white gap over forty, adding to about zero point one three.")

BASE = 0.72
SCALE = 1.95 / 120         # inches for one plant
HALF = 0.2


def group(c, xc, obs, exp, name):
    for x, count, fill in ((xc - 0.23, obs, tint("accent", 0.55)), (xc + 0.23, exp, tint("ink", 0.9))):
        vbar(c, x, BASE, count * SCALE, HALF, fill=fill)
        c.text((x, BASE + count * SCALE), str(count), pos="above")
    c.text((xc, BASE - 0.04), name, pos="below")


@figure("f4-12-observed-expected", size=SIZE, alt=ALT)
def observed_expected(c):
    page(c, *SIZE)
    c.segment((0.1, BASE), (4.5, BASE), color="mutedtext", width=1.0)
    group(c, 0.85, 118, 120, "purple")
    group(c, 2.35, 42, 40, "white")

    for y, name, fill in ((2.35, "observed", tint("accent", 0.55)), (2.1, "expected", tint("ink", 0.9))):
        c.rounded_rect(3.4, y - 0.065, 3.62, y + 0.065, 0.02, width=0.9, fill=fill)
        c.text((3.66, y), name, pos="right")

    assert round((118 - 120) ** 2 / 120 + (42 - 40) ** 2 / 40, 2) == 0.13
    c.text((2.3, 0.2), r"$\chi^2 = \frac{(118-120)^2}{120} + \frac{(42-40)^2}{40} \approx 0.13$", size="normalsize")
