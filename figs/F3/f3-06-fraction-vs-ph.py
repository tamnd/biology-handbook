"""F3, Chapter 6, fig:fraction-vs-ph. How much of a group carries charge, as the pH passes its pKa."""

import math

from _f3_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

PKA = 4.0

ALT = ("A graph with pH on the horizontal axis from 0 to 14 and the fraction of a carboxyl group that has lost its"
       " proton, and so carries a negative charge, on the vertical axis from 0 to 1. The curve is a smooth S-shape"
       " that passes through one half at the pKa of 4, where half the groups are charged. A dashed vertical line at"
       " pH 7 meets the curve near the top, where the fraction charged is about 0.999. A note reads at a pH two or"
       " more units above the pKa the group is more than 99 percent charged.")


@figure("f3-06-fraction-vs-ph", size=(w(0.85), 2.9), aspect="auto", alt=ALT)
def fraction_vs_ph(c):
    c.axes(0, 14, 0, 1.0, xlabel=r"\mathrm{pH}", ylabel=r"\text{fraction charged}",
           xticks=(0, 2, 4, 6, 8, 10, 12, 14), yticks=(0, 0.5, 1.0))
    c.function(lambda ph: 1 / (1 + 10 ** (PKA - ph)), 0, 14, n=200, color="accent", width=1.4)
    # the half point at pH = pKa
    c.point((PKA, 0.5), color="ink", r=2.0)
    c.helper((0, 0.5), (PKA, 0.5))
    c.helper((PKA, 0), (PKA, 0.5))
    c.label((PKA, 0.5), r"\mathrm{pH}=\mathrm{p}K_\mathrm{a}", pos="right", size="footnotesize", color="ink")
    c.text((PKA, 0.4), "half charged", pos="below", size="footnotesize", color="mutedtext")
    # pH 7
    f7 = 1 / (1 + 10 ** (PKA - 7))
    c.helper((7, 0), (7, f7))
    c.point((7, f7), color="accent", r=2.0)
    c.text((7.2, 0.86), "pH 7: fully charged", pos="right", size="footnotesize", color="accent")
    c.text((7, 0.12), "two units above the pKa: over 99 percent charged",
           pos="center", size="footnotesize", color="mutedtext")
