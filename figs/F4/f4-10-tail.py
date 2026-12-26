"""F4, Chapter 10, fig:tail. The p value as the tail of the null distribution: the share of shuffled gaps that reach

at least as far from zero as the real gap of eight beats a minute.
"""

from _f4_10 import CODE, null_hist, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A histogram of ten thousand shuffled differences in heart rate, in the shape of a mound centred on a gap of"
       " zero and running from about minus twelve to plus twelve beats a minute. A solid vertical line stands at plus"
       " eight, headed the gap you saw. The bars at plus eight and beyond, out in the right tail, are shaded, and a"
       " matching set of bars at minus eight and beyond in the left tail is shaded too. A label points to the shaded"
       " tails and reads the p value is the share of shuffles out here. A note reads three hundred and twenty of ten"
       " thousand shuffles reached this far, so p is about zero point zero three.")

N, VMIN, VMAX, BINW, PEAK = 25, -12, 12, 0.34, 2.8
YB, GAP = 1.0, 8.0
X0 = 0.6


@figure("f4-10-tail", size=(w(0.9), 3.0), aspect="auto", alt=ALT)
def tail(c):
    xof = null_hist(c, X0, YB, N, BINW, PEAK, VMIN, VMAX, GAP)

    for v in (VMIN, 0, GAP, VMAX):
        c.text((xof(v), YB - 0.1), str(int(v)), pos="below", size="scriptsize", color="mutedtext")
    c.text((xof(0), YB - 0.6), "gap between the groups (beats a minute)", pos="below",
           size="scriptsize", color="mutedtext")

    c.segment((xof(GAP), YB), (xof(GAP), YB + PEAK + 0.35), color="ink", width=1.3)
    c.text((xof(GAP), YB + PEAK + 0.4), "the gap you saw", pos="above", size="scriptsize")

    c.path([(xof(GAP) + 0.2, YB + 1.2), (xof(10.5), YB + 1.2)], color="accent", width=0.9, arrow="->")
    c.text((xof(10.5), YB + 1.3), "the p value:", pos="above", size="scriptsize", color="accent")
    c.text((xof(10.5), YB + 0.95), "share out here", pos="below", size="scriptsize", color="accent")

    c.text((xof(0), YB - 1.15), r"320 of 10,000 shuffles reached this far, so $p \approx 0.03$",
           pos="below", size="scriptsize", color="mutedtext")
