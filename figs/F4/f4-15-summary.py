"""F4, Chapter 15, fig:summary. The chapter on one picture: choose the effect size, the level and the power, put
them through the rule of sixteen to get the sample size, and so land high on the power curve. Decide the size
before you start.
"""

from _f4_15 import CODE, power, w  # noqa: F401
from _f4_page import page, plot, words
from bhb.figlib import figure, tint

ALT = ("The method in three stages, left to right, joined by arrows. The first box reads choose the effect size, the"
       " level and the power. The middle box holds the rule, n equals sixteen over delta squared. The last stage is a"
       " small power curve that rises and then flattens, with a dashed line at a power of 0.80 and a point where the"
       " curve crosses it, marked enough units to catch it. A heading across the top reads decide the size before you"
       " start.")

SIZE = (w(0.9), 1.75)
DELTA, TARGET, NSTAR, NMAX = 0.5, 0.80, 64, 130


@figure("f4-15-summary", size=SIZE, alt=ALT)
def summary(c):
    wid, hei = page(c, *SIZE)
    c.text((wid / 2, hei - 0.08), "decide the size before you start")
    low, high = 0.06, 1.06
    mid = (low + high) / 2

    # stage 1: the choices
    c.rounded_rect(0.0, low, 1.3, high, 0.05, color="muted", width=1.0, fill=tint("ink", 0.97))
    c.text((0.65, high - 0.18), "choose", color="muted")
    words(c, 0.65, high - 0.42, ["the effect size,", "the level and", "the power"])
    c.segment((1.36, mid), (1.63, mid), color="muted", width=1.1, arrow="->")

    # stage 2: the rule
    c.rounded_rect(1.69, low, 2.69, high, 0.05, color="muted", width=1.0, fill=tint("accent", 0.9))
    c.label((2.19, mid), r"n = \frac{16}{\delta^2}", pos="center", size="footnotesize")
    c.segment((2.75, mid), (3.02, mid), color="muted", width=1.1, arrow="->")

    # stage 3: the power curve reached
    f = plot(c, (0, NMAX), (0, 1), (3.5, low, wid - 0.04, high), ylabel="power", yticks=(TARGET,),
             yticklabels=("0.80",))
    c.segment(f(0, TARGET), f(NMAX, TARGET), color="muted", width=0.8, dash="dashed")
    c.curve([f(n, power(n, DELTA)) for n in range(2, NMAX + 1, 2)], width=1.3)
    c.point(f(NSTAR, power(NSTAR, DELTA)), r=2.2)
    c.segment(f(NSTAR, power(NSTAR, DELTA)) + (0.03, -0.08), f(NSTAR, 0.5) + (0.08, 0), color="muted", width=0.6)
    words(c, f(80, 0)[0], f(0, 0.38)[1], ["enough units", "to catch it"])
