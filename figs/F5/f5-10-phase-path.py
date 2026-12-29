"""F5, Chapter 10, fig:f5-10-phase-path (03-the-top-of-the-wave.md). The outbreak against time, and as a path in the plane of S
and I with two other starts."""

from _f5_10 import CODE, ILL, OVER, SUS, Plot, school, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.65
NAME = {1000: "1,000"}


@figure("f5-10-phase-path", size=(W, H), aspect="equal",
        alt="Panel a: S, I and R against days from 0 to 60. S falls from 990 to 200, I rises to 158 on day 17.5 and falls"
            " to 0, R rises to 799. Panel b: number ill against number susceptible. Three paths start near the lower"
            " right corner, with 990, 800 and 650 susceptible people, and run to the left. Each rises until S is 500,"
            " marked by a vertical dashed line, and then falls to the axis, the first one at 200, the second at 274 and"
            " the third at 349.")
def phase_path(c):
    c.view(0, W, 0, H)
    c.text((0.02, 2.54), "\\strut (a)~number of people", pos="right")
    f = Plot(c, (0, 60), (0, 1000), (0.48, 0.5, 2.3, 2.1))
    f.axes((0, 20, 40, 60), (0, 500, 1000), "day", yname=lambda v: NAME.get(v, str(v)))
    a = school(990, 60)[::25]
    for k, colour in ((1, SUS), (2, ILL), (3, OVER)):
        f.line(a[:, 0], a[:, k], color=colour, width=1.6)
    f.say(55, 275, "$S$", pos="center")
    f.say(26, 160, "$I$", pos="center")
    f.say(55, 700, "$R$", pos="center")
    c.text((2.68, 2.54), "\\strut (b)~ill people, $I$", pos="right")
    g = Plot(c, (0, 1000), (0, 170), (3.05, 0.5, 5.05, 2.1))
    g.axes((0, 200, 500, 1000), (0, 50, 100, 150), "susceptible people, $S$", xname=lambda v: NAME.get(v, str(v)))
    c.segment(g(500, 0), g(500, 176), color="mutedtext", width=0.8, dash="dashed")
    for s0, k in ((990, 0.62), (800, 0.45), (650, 0.35)):
        rows = school(s0, 160)[::25]
        g.line(rows[:, 1], rows[:, 2], color=ILL, width=1.5)
        g.dot(s0, 10, ILL, r=0.03)
        top = rows[:, 2].argmax()
        for target in (k * rows[top, 2],):
            j = top + abs(rows[top:, 2] - target).argmin()
            c.arrow(g(*rows[j - 1, 1:3]), g(*rows[j + 1, 1:3]), color=ILL, width=1.5)
            j = abs(rows[:top, 2] - target - 0.12 * rows[top, 2]).argmin()
            c.arrow(g(*rows[j - 1, 1:3]), g(*rows[j + 1, 1:3]), color=ILL, width=1.5)
    g.say(530, 168, "threshold", color="mutedtext")
