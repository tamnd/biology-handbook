"""F4, Chapter 14, fig:opening-plate. The cricket chirp rate against air temperature: five evenings climbing close
to one rising line. The question: can one measurement tell you the other?
"""

from _f4_14 import CODE, CHIRP, TEMP, line, scatter, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A scatter plot. The horizontal axis is air temperature in degrees Celsius, from about ten to twenty-four. The"
       " vertical axis is the number of chirps a snowy tree cricket makes in fifteen seconds, from about twenty to"
       " forty-five. Five points climb from the lower left to the upper right: a cool evening near fourteen degrees"
       " sits low at about twenty-six chirps, and a warm evening near twenty-two degrees sits high at about"
       " forty-three chirps. The points lie close to one straight rising line, drawn faintly through them. A heading"
       " asks, can one measurement tell you the other?")

XLO, XHI = 10, 24
YLO, YHI = 20, 45


@figure("f4-14-opening-plate", size=(w(1.0), 3.3), aspect="auto", alt=ALT)
def opening_plate(c):
    c.axes(XLO, XHI, YLO, YHI, xlabel=r"\text{temperature / }^\circ\text{C}", ylabel=r"\text{chirps / 15 s}",
           xticks=(10, 14, 18, 22), yticks=(20, 30, 40), origin=(XLO, YLO))
    c.text((17, 48.4), "can one measurement tell you the other?", pos="center", size="footnotesize")
    c.segment((11, line(11)), (23.5, line(23.5)), color="muted", width=1.0)      # inside the axes
    scatter(c, TEMP, CHIRP)
