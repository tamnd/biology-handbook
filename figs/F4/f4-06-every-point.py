"""F4, Chapter 6, fig:every-point. One small sample drawn two ways. A bar of the mean beside a strip of the five
points it came from, so the reader sees the spread and the single values the bar swallowed.
"""

import statistics

from _f4_06 import errorbar, strip, w
from bhb.figlib import figure

DATA = [4.0, 4.2, 6.1, 7.8, 8.1]        # mean about 6
JIT = [-0.12, 0.12, 0.0, -0.1, 0.1]

ALT = ("Two columns for one small sample of five measurements of root length in centimetres. The left column, marked"
       " bar, shows a single bar rising to the mean of about six centimetres with an error bar. The right column,"
       " marked every point, shows the five points up the same scale: two near four, one near six and two near eight,"
       " so the spread from four to eight is plain and each root is one dot. A note reads with five points, draw them"
       " all.")


@figure("f4-06-every-point", size=(w(0.75), 3.1), aspect="auto", alt=ALT)
def every_point(c):
    c.axes(0, 3.0, 0, 10.3, xlabel="", ylabel=r"\text{root length (cm)}", xticks=(), yticks=(0, 2, 4, 6, 8, 10))
    errorbar(c, 0.8, statistics.fmean(DATA), statistics.stdev(DATA), half=0.36)
    strip(c, 2.2, DATA, JIT, r=2.4)
    c.text((0.8, -0.8), "\\strut bar")
    c.text((2.2, -0.8), "\\strut every point")
    c.text((1.5, -2.2), "with five points, draw them all", color="mutedtext")
