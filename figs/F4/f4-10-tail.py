"""F4, Chapter 10, fig:tail. The p value as the tail of the null distribution: the share of shuffled gaps that reach

at least as far from zero as the real gap of eight beats a minute.
"""

from _f4_10 import CODE, GAP, null_hist, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A histogram of ten thousand shuffled differences in heart rate, in the shape of a mound centred on a gap"
       " of zero and running from about minus twelve to plus twelve beats a minute. A solid vertical line stands"
       " at plus eight, headed the gap you saw. The bars at plus eight and beyond, out in the right tail, are"
       " shaded, and a matching set of bars at minus eight and beyond in the left tail is shaded too. Labels with"
       " an arrow to each shaded tail read the p value is the share of shuffles out here, and out here. A note"
       " reads three hundred and twenty of ten thousand shuffles reached this far, so p is about zero point zero"
       " three.")

W, H = w(0.9), 2.68
YB = 0.84


@figure("f4-10-tail", size=(W, H), alt=ALT)
def tail(c):
    c.view(0, W, 0, H)
    xof = null_hist(c, 0.3, YB, 0.165, 1.42)

    for v in (-12, -8, 0, 8, 12):
        c.text((xof(v), YB - 0.14), f"${v}$", size="footnotesize", color="mutedtext")
    c.text((xof(0), YB - 0.35), "gap between the groups (beats a minute)", size="footnotesize", color="mutedtext")

    c.segment((xof(GAP), YB), (xof(GAP), YB + 1.58), color="ink", width=1.3)
    c.text((xof(GAP), YB + 1.7), "the gap you saw", size="footnotesize")

    c.text((xof(GAP) + 0.12, YB + 0.96), "the p value:", pos="right", size="footnotesize", color="accent", gap=0)
    c.text((xof(GAP) + 0.12, YB + 0.79), "share out here", pos="right", size="footnotesize", color="accent", gap=0)
    c.text((xof(-9.3), YB + 0.79), "and out here", size="footnotesize", color="accent")
    for v in (-9, 9):
        c.path([(xof(v * 1.04), YB + 0.67), (xof(v), YB + 0.15)], color="accent", width=1.0, arrow="->")

    c.text((W / 2, 0.15), r"320 of 10,000 shuffles reached this far, so $p \approx 0.03$", size="footnotesize")
