"""F4, Chapter 15, fig:power-curve. Power against the number of units in each group, for a fixed effect size of
0.5 at the five-in-a-hundred level. The curve climbs steeply from the start, then flattens as it nears one. It crosses the usual target of 0.80 at about sixty-four in each group.
"""

from _f4_15 import CODE, power, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A curve of power against the number of units in each group, for an effect size of zero point five. The"
       " horizontal axis runs from zero to one hundred and thirty, the vertical from zero to one. The curve starts"
       " low on the left, climbs steeply from the start, then flattens as it nears the top. A dashed horizontal"
       " line marks a power of zero point eight, and a dashed vertical line drops from where the curve meets it down"
       " to sixty-four on the axis, with a marked point at the crossing. The steep start and flat top show that the"
       " first units bought a lot of power and later ones buy less.")

NMAX, TARGET, NSTAR = 130, 0.80, 64
DELTA = 0.5


@figure("f4-15-power-curve", size=(w(0.9), 3.1), aspect="auto", alt=ALT)
def power_curve(c):
    c.axes(0, NMAX, 0, 1.0, xlabel=r"\text{units in each group}", ylabel=r"\text{power}",
           xticks=(0, 40, 80, 120), yticks=(0, 0.5, 1.0))

    c.segment((0, TARGET), (NSTAR, TARGET), color="mutedtext", width=0.9, dash="dashed")
    c.segment((NSTAR, 0), (NSTAR, TARGET), color="mutedtext", width=0.9, dash="dashed")
    c.text((2, TARGET), "0.80", pos="above right", size="scriptsize", color="mutedtext")

    c.function(lambda n: power(n, DELTA), 2, NMAX, n=240, color="accent", width=1.4)
    c.point((NSTAR, power(NSTAR, DELTA)), color="ink", r=2.2)
    c.text((NSTAR, 0), "64", pos="below", size="scriptsize", color="mutedtext")

    c.text((95, 0.33), "effect size 0.5", pos="center", size="scriptsize", color="mutedtext")
