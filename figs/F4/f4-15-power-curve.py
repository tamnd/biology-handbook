"""F4, Chapter 15, fig:power-curve. Power against the number of units in each group, for a fixed effect size of
0.5 at the five-in-a-hundred level: the power of the two-sided t test, worked out for each size. The curve climbs
steeply from the start, then flattens as it nears one. It meets the usual target of 0.80 at sixty-four in each group.
"""

from _f4_15 import CODE, power, w  # noqa: F401
from _f4_page import page, plot
from bhb.figlib import figure

ALT = ("A curve on axes. The horizontal axis is the number of units in each group, from zero to one hundred and"
       " thirty. The vertical axis is the power, from zero to one. The curve starts low at small groups, climbs"
       " steeply from the start, then bends over and flattens as it nears one on the right. A dashed horizontal line"
       " marks a power of 0.80, and a dashed vertical line drops from where the curve meets it to a group of 64, with"
       " a point at the crossing. A note reads effect size 0.5.")

SIZE = (w(0.9), 3.0)
NMAX, TARGET, NSTAR, DELTA = 130, 0.80, 64, 0.5


@figure("f4-15-power-curve", size=SIZE, alt=ALT)
def power_curve(c):
    wid, _ = page(c, *SIZE)
    f = plot(c, (0, NMAX), (0, 1), (0.42, 0.45, wid - 0.22, 2.55), xlabel="units in each group", ylabel="power",
             xticks=(0, 20, 40, 64, 80, 100, 120), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1),
             yticklabels=("0", "0.20", "0.40", "0.60", "0.80", "1"))
    assert round(power(NSTAR, DELTA), 2) == TARGET > power(NSTAR - 1, DELTA)
    c.path([f(0, TARGET), f(NSTAR, TARGET), f(NSTAR, 0)], color="muted", width=0.9, dash="dashed")
    c.curve([f(n, power(n, DELTA)) for n in range(2, NMAX + 1)], width=1.4)
    c.point(f(NSTAR, power(NSTAR, DELTA)), r=2.2)
    c.text(f(97, 0.4), "effect size 0.5")
