"""F4, Chapter 14, fig:extrapolation. The cricket line solid across the five points and dashed beyond them: the
dashed part runs below zero at the cold end and climbs past any count in the data at the hot end. The solid part is
the result; the dashed part is the warning.
"""

from _f4_14 import CODE, CHIRP, TEMP, line, scatter, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A scatter plot of chirps against temperature over a wide range, from zero to thirty-six degrees. The five"
       " measured points sit between fourteen and twenty-two degrees, and the fitted line is drawn solid across that"
       " stretch. Beyond the points the line is dashed: to the cold side it falls below zero chirps near zero"
       " degrees, a count no cricket can make; to the hot side it climbs to about seventy chirps, far past any count"
       " in the data. A faint level line marks zero chirps, and the band of the measured range is shaded. The solid"
       " part fits the data and the dashed part is the warning.")

XLO, XHI = 0, 36
YLO, YHI = -8, 72
D0, D1 = 14, 22         # the range of the data


@figure("f4-14-extrapolation", size=(w(0.9), 3.1), aspect="auto", alt=ALT)
def extrapolation(c):
    c.axes(XLO, XHI, YLO, YHI, xlabel=r"\text{temperature / }^\circ\text{C}", ylabel=r"\text{chirps / 15 s}",
           xticks=(0, 10, 20, 30), yticks=(0, 20, 40, 60), origin=(XLO, YLO))
    c.region([(D0, YLO + 0.4), (D1, YLO + 0.4), (D1, YHI), (D0, YHI)], color="ink", k=0.93)      # clear of the axis
    c.segment((XLO, 0), (XHI, 0), color="mutedtext", width=0.7, dash="dashed")
    c.segment((XLO, line(XLO)), (D0, line(D0)), color="accent", width=1.1, dash="dashed")
    c.segment((D0, line(D0)), (D1, line(D1)), color="accent", width=1.4)
    c.segment((D1, line(D1)), (XHI, line(XHI)), color="accent", width=1.1, dash="dashed")
    scatter(c, TEMP, CHIRP)
    c.text((18, YHI - 8), "data", pos="above", size="scriptsize", color="mutedtext")
