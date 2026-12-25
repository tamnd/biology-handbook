"""F4, Chapter 6, fig:every-point. One small sample drawn two ways. A bar of the mean beside a strip of the five
points it came from, so the reader sees the spread and the two low values the bar swallowed.
"""

from _f4_06 import CODE, errorbar, strip, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two columns for one small sample of five measurements of root length in centimetres. The left column, headed"
       " bar, shows a single bar rising to the mean of about six centimetres with a short error bar. The right"
       " column, headed every point, shows the five points up the same scale: two near four, one near six and two"
       " near eight, so the spread from four to eight is plain and each root is one dot. A note reads with five"
       " points, draw them all.")

DATA = [4.0, 4.2, 6.1, 7.8, 8.1]        # mean about 6
JIT = [-0.12, 0.12, 0.0, -0.1, 0.1]
VLO, VHI, Y0, Y1 = 0, 10, 0.6, 5.6


@figure("f4-06-every-point", size=(w(0.75), 3.1), aspect="auto", alt=ALT)
def every_point(c):
    c.axes(0, 2.6, VLO, VHI, xlabel="", ylabel=r"\text{root length}", xticks=(), yticks=(0, 5, 10),
           yticklabels=("0", "5", "10"))
    errorbar(c, 0.7, 6.04, 2.0, Y0, Y1, VLO, VHI, half=0.34)
    c.text((0.7, Y0 - 0.1), "bar", pos="below", size="footnotesize", color="mutedtext")
    strip(c, 1.9, DATA, Y0, Y1, VLO, VHI, JIT)
    c.text((1.9, Y0 - 0.1), "every point", pos="below", size="footnotesize", color="mutedtext")
    c.text((1.3, 9.6), "with five points, draw them all", pos="center", size="scriptsize", color="mutedtext")
