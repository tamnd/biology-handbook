"""F2, Chapter 8, fig:balance-scale. Balancing as a pair of scales: one of each tilts, whole units on both pans bring
the two sides level."""

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.school import balance


@figure("f2-08-balance-scale", size=(w(0.85), 3.4), panels=2, cols=1,
        alt="Two balance scales, one above the other. The top scale is tilted: on its left pan is one methane unit"
            " and one oxygen unit, on its right pan one carbon dioxide and one water, and a note says the oxygen and"
            " hydrogen do not match. The bottom scale is level: on its left pan one methane and two oxygen, on its"
            " right pan one carbon dioxide and two water, and a note says one carbon, four hydrogen and four oxygen on"
            " each side.")
def balance_scale(a, b):
    balance(a, [r"\mathrm{CH_4}", r"\mathrm{O_2}"], [r"\mathrm{CO_2}", r"\mathrm{H_2O}"], tilt=9.0)
    a.caption = "one of each: the oxygen and hydrogen do not match"
    balance(b, [r"\mathrm{CH_4}", r"2\,\mathrm{O_2}"], [r"\mathrm{CO_2}", r"2\,\mathrm{H_2O}"], tilt=0.0)
    b.caption = "with the coefficient 2: one C, four H and four O on each side"
