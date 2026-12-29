"""F5, Chapter 10, fig:f5-10-threshold (02-when-an-outbreak-can-grow.md). The same disease with 990 and with 390 susceptible
people, and the account of one ill person."""

from _f5_10 import CODE, ILL, OVER, Plot, school, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.55
NAME = {1000: "1,000"}


@figure("f5-10-threshold", size=(W, H), aspect="equal",
        alt="Panel a: number ill against days. From 1,000 people with 990 susceptible the solid curve rises from 10 to a"
            " peak of 158 on day 17.5 and falls. With 390 susceptible the dashed curve falls from 10 from the first day."
            " Panel b: rates for each ill person per day against the number of susceptible people from 0 to 1,000. New"
            " cases rise as a straight line from 0 to 0.5. Recoveries are a level line at 0.25. The lines cross at 500,"
            " the threshold. Left of it is named shrinks and right of it grows.")
def threshold(c):
    c.view(0, W, 0, H)
    c.text((0.02, 2.44), "\\strut (a)~number of ill people", pos="right")
    f = Plot(c, (0, 50), (0, 170), (0.4, 0.5, 2.3, 2.05))
    f.axes((0, 10, 20, 30, 40, 50), (0, 50, 100, 150), "day")
    a, b = school(990, 50)[::25], school(390, 50)[::25]
    f.line(a[:, 0], a[:, 2], color=ILL, width=1.6)
    f.line(b[:, 0], b[:, 2], color=ILL, width=1.6, dash="dashed")
    f.say(24.5, 135, "$S = 990$")
    f.say(17.5, 19, "$S = 390$", pos="center")
    c.text((2.72, 2.44), "\\strut (b)~per ill person per day", pos="right")
    g = Plot(c, (0, 1000), (0, 0.55), (3.05, 0.5, 5.05, 2.05))
    g.axes((0, 500, 1000), (0, 0.25, 0.5), "susceptible people, $S$", xname=lambda v: NAME.get(v, str(v)))
    c.segment(g(500, 0), g(500, 0.55), color="mutedtext", width=0.8, dash="dashed")
    g.line((0, 1000), (0, 0.5), color=ILL, width=1.6)
    g.line((0, 1000), (0.25, 0.25), color=OVER, width=1.6)
    g.dot(500, 0.25, "ink", r=0.036)
    g.say(690, 0.47, "new cases", pos="center")
    g.say(20, 0.295, "recoveries")
    g.say(275, 0.035, "shrinks", pos="center", color="mutedtext")
    g.say(760, 0.035, "grows", pos="center", color="mutedtext")
