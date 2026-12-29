"""A2, Chapter 2, fig:a2-02-summary. Three panels: a loop that holds, a loop that pushes on, and the limits that a person is compared with."""

import math

from _a2_02 import CODE, PALE, Plot, bell, house_door, say, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. Holds: a curve rises under a load to a level above the dashed line of the set point, and falls back in equal shares when the load ends. Pushes on: a curve grows faster and faster and drops at a"
       " door sign that marks the end. Compares: a bell curve with pale middle and two coloured tails, with 95 of 100 in the middle.")
W, H = 1.72, 1.95
BOX = (0.12, 1.62, 0.50, 1.72)


def axes(c):
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0)], width=0.7)
    c.path([(x0, y0), (x0, y1)], width=0.7)


@figure("a2-02-summary", size=(w(1), 2.1), panels=3, cols=3, alt=ALT)
def summary(a, b, c):
    a.view(0, W, 0.2, H)
    p = Plot(a, BOX, (0, 10), (-0.35, 1.5))
    y0 = BOX[2]
    a.polygon([(p.at(1, 0)[0], y0), (p.at(6, 0)[0], y0), (p.at(6, 0)[0], y0 + 0.11), (p.at(1, 0)[0], y0 + 0.11)], fill=PALE, color="ink", width=0.5)
    axes(a)
    say(a, p.at(3.5, 0)[0], y0 - 0.13, "load")
    p.level(0)
    up = 1 - math.exp(-5)
    p.draw(lambda t: 0 if t < 1 else (1 - math.exp(-(t - 1)) if t < 6 else up * math.exp(-(t - 6))), 0, 10, n=400)
    q = p.at(3.7, 0.5)
    a.path([p.at(2.6, 0.04), p.at(2.6, 0.74)], width=0.8, arrow="<->")
    say(a, p.at(2.6, 0)[0] + 0.05, q[1], "error", pos="right", gap=0)
    say(a, p.at(10, 0)[0], p.at(0, 0)[1] - 0.0 - 0.12, "set point", pos="left", gap=0)
    a.caption = "holds"
    b.view(0, W, 0.2, H)
    p = Plot(b, BOX, (0, 10), (0, 1.3))
    axes(b)
    p.draw(lambda t: 0.012 * math.exp(0.6 * t), 0, 7.2)
    top = 0.012 * math.exp(0.6 * 7.2)
    p.draw(lambda t: top * math.exp(-4.5 * (t - 7.2)), 7.2, 10)
    house_door(b, p.at(8.9, 0)[0], p.at(0, 0.52)[1], 0.44)
    say(b, p.at(8.9, 0)[0], p.at(0, 0.52)[1] - 0.16, "end")
    say(b, (BOX[0] + BOX[1]) / 2, BOX[2] - 0.13, "time")
    b.caption = "pushes on"
    c.view(0, W, 0.2, H)
    p = Plot(c, BOX, (-3, 3), (0, 1.12))
    bell(p, 0, 1, -3, 3, -1.96, 1.96)
    c.path([(BOX[0], BOX[2]), (BOX[1], BOX[2])], width=0.7)
    say(c, *p.at(0, 0.15), "95 of 100")
    say(c, (BOX[0] + BOX[1]) / 2, BOX[2] - 0.13, "healthy people")
    c.caption = "compares"
