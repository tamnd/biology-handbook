"""F4, Chapter 14, fig:scatter. The five cricket evenings plotted on labelled axes, a tight cloud climbing to the
right. No line yet: this is the first look, before any number.
"""

from _f4_14 import CODE, CHIRP, TEMP, scatter, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A scatter plot on labelled axes. The horizontal axis is air temperature in degrees Celsius from ten to"
       " twenty-four, the vertical axis the number of chirps in fifteen seconds from twenty to forty-five. Five"
       " points climb steadily from the lower left, at fourteen degrees and twenty-six chirps, to the upper right, at"
       " twenty-two degrees and forty-three chirps. The points sit close to one straight rising path, a tight cloud."
       " No line is drawn through them yet.")

XLO, XHI = 10, 24
YLO, YHI = 20, 45


@figure("f4-14-scatter", size=(w(0.9), 3.0), aspect="auto", alt=ALT)
def scatter_plot(c):
    c.axes(XLO, XHI, YLO, YHI, xlabel=r"\text{temperature / }^\circ\text{C}", ylabel=r"\text{chirps / 15 s}",
           xticks=(10, 14, 18, 22), yticks=(20, 30, 40), origin=(XLO, YLO))
    scatter(c, TEMP, CHIRP)
