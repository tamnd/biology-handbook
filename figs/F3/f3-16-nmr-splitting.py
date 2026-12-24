"""F3, Chapter 16, fig:nmr-splitting. The n plus 1 rule on ethanol: a triplet and a quartet."""

from _f3_16 import CODE, stick, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A picture of the n plus 1 rule on the ethanol skeleton. On the left, the structure CH3-CH2-OH with an arrow"
       " from the CH2 group to the CH3 group and back. On the right, two outcomes. The CH3 looks at its neighbour the"
       " CH2, which has 2 hydrogens, so it is split into 2 plus 1 equals 3 lines, drawn as a triplet. The CH2 looks"
       " at its neighbour the CH3, which has 3 hydrogens, so it is split into 3 plus 1 equals 4 lines, drawn as a"
       " quartet. A caption reads a set of hydrogens is split into one more line than the hydrogens on the next"
       " carbon.")


def group(c, x, n, label, rule, y):
    span = 0.14 * (n - 1)
    for i in range(n):
        stick(c, x - span / 2 + i * 0.14, 0.8, y0=y, color="ink", width=1.2)
    c.label((x, y + 0.8), label, pos="above", size="scriptsize", color="ink")
    c.text((x, y - 0.1), rule, pos="below", size="scriptsize", color="mutedtext")


@figure("f3-16-nmr-splitting", size=(w(0.9), 3.1), aspect="auto", alt=ALT)
def nmr_splitting(c):
    # left: the ethanol skeleton
    c.label((1.4, 2.6), r"\mathrm{CH_3{-}CH_2{-}OH}", pos="center", size="footnotesize", color="ink")
    c.arrow((1.0, 2.35), (1.75, 2.35), color="accent", width=0.8)
    c.arrow((1.75, 2.15), (1.0, 2.15), color="accent", width=0.8)
    c.text((1.4, 1.85), "each looks at its neighbour", pos="center", size="scriptsize", color="mutedtext")
    # right: the two outcomes
    group(c, 3.6, 3, r"\mathrm{CH_3}", r"2{+}1 = 3, a triplet", 1.4)
    group(c, 5.2, 4, r"\mathrm{CH_2}", r"3{+}1 = 4, a quartet", 1.4)
    c.text((3.3, 0.35),
           "a set of hydrogens is split into one more line than the hydrogens on the next carbon",
           pos="center", size="scriptsize", color="ink")
