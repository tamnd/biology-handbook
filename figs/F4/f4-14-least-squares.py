"""F4, Chapter 14, fig:least-squares. The least-squares line through the five cricket points, with a short vertical
bar from each point off the line to show the gap the line leaves. The gaps are small and fall on both sides.
"""

from _f4_14 import CODE, CHIRP, TEMP, line, scatter, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A scatter plot of the five cricket points on axes of chirps against temperature, with the fitted straight"
       " line drawn through them. The point at fourteen degrees lies on the line. From each of the other four a short"
       " vertical bar runs to the line, one chirp long, marking the gap between the counted chirp rate and the rate"
       " the line predicts. Two of the points sit above the line and two sit below it, the mark of a line that fits."
       " The line rises by two chirps for each degree.")

XLO, XHI = 12, 24
YLO, YHI = 22, 46


@figure("f4-14-least-squares", size=(w(0.9), 3.0), aspect="auto", alt=ALT)
def least_squares(c):
    c.axes(XLO, XHI, YLO, YHI, xlabel=r"\text{temperature / }^\circ\text{C}", ylabel=r"\text{chirps / 15 s}",
           xticks=(12, 16, 20, 24), yticks=(25, 35, 45), origin=(XLO, YLO))
    c.segment((XLO, line(XLO)), (XHI, line(XHI)), color="accent", width=1.3)
    for x, y in zip(TEMP, CHIRP):
        c.segment((x, y), (x, line(x)), color="mutedtext", width=0.8, dash="dashed")
    scatter(c, TEMP, CHIRP)
