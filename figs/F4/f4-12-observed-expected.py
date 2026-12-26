"""F4, Chapter 12, fig:observed-expected. A pea cross against a three to one ratio. For each colour, the observed
count stands beside the count the ratio expects. The gaps are small, so the chi-square statistic is small.
"""

from _f4_12 import CODE, vbar, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A paired bar chart for a pea cross with two groups, purple and white. In the purple group an observed bar of"
       " one hundred and eighteen stands beside an expected bar of one hundred and twenty, almost the same height. In"
       " the white group an observed bar of forty-two stands beside an expected bar of forty, again almost the same"
       " height. A small bracket marks each gap. Below, the chi-square sum is written out as the squared purple gap"
       " over one hundred and twenty plus the squared white gap over forty, adding to about zero point one three. A"
       " caption reads small gaps, small chi-square, the counts fit.")

YBASE = 1.3
SCALE = 1.0 / 40.0         # count to height
HALF = 0.3
OFF = 0.38


def group(c, xc, obs, exp, name):
    vbar(c, xc - OFF, YBASE, obs * SCALE, HALF, fill=tint("accent", 0.55))
    vbar(c, xc + OFF, YBASE, exp * SCALE, HALF, fill=tint("ink", 0.9))
    c.text((xc - OFF, YBASE + obs * SCALE), str(obs), pos="above", size="scriptsize")
    c.text((xc + OFF, YBASE + exp * SCALE), str(exp), pos="above", size="scriptsize")
    c.text((xc, YBASE - 0.1), name, pos="below", size="footnotesize")


@figure("f4-12-observed-expected", size=(w(0.9), 3.1), aspect="auto", alt=ALT)
def observed_expected(c):
    c.segment((0.6, YBASE), (9.4, YBASE), color="mutedtext", width=1.0)
    group(c, 2.6, 118, 120, "purple")
    group(c, 5.4, 42, 40, "white")

    c.text((8.2, 3.5), "observed", pos="center", size="scriptsize")
    vbar(c, 7.5, 3.4, 0.2, 0.18, fill=tint("accent", 0.55))
    c.text((8.2, 3.0), "expected", pos="center", size="scriptsize")
    vbar(c, 7.5, 2.9, 0.2, 0.18, fill=tint("ink", 0.9))

    c.text((5.0, 0.35),
           r"$\chi^2 = \frac{(118-120)^2}{120} + \frac{(42-40)^2}{40} \approx 0.13$",
           pos="center", size="footnotesize")
    c.caption = "small gaps, small chi-square, the counts fit"
