"""F5, Chapter 3, fig:f5-03-step-to-rate. A patch of 100 plants that grows by 0.1 per day for each plant: with steps
of 10, 5 and 1 days and without steps, and the slope at the start as a limit of mean slopes."""

import math

from _f5_03 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two graphs of plants against days, from 100 plants at day 0. Panel a: three lines of straight pieces end at day"
       " 10 at 200 with one step, at 225 with two steps and at 259 with ten steps. The smooth curve above them ends at"
       " 272. Panel b: the smooth curve with three straight lines from its point at day 0. The line to day 10 has the"
       " slope 17.2, the line to day 5 has 13.0, and the line that touches the curve has 10.")
R = 0.1
BOX = (0.36, 1.86, 0.42, 1.98)


def N(t):
    return 100 * math.exp(R * t)


def plot(c, name):
    c.view(0, 2.52, 0, 2.4)
    p = Plot(c, BOX, (0, 10), (0, 300))
    p.frame((0, 5, 10), (0, 100, 200, 300), "days", "plants")
    c.caption = name
    return p


def end_label(c, p, y, y_text, words):
    x, yy = p.at(10, y)
    t = p.at(10, y_text)[1]
    c.segment((x + 0.03, yy), (x + 0.12, t), color="muted", width=0.4)
    c.text((x + 0.14, t), "\\strut " + words, pos="right", gap=0)


@figure("f5-03-step-to-rate", size=(w(1), 2.85), panels=2, cols=2, alt=ALT)
def step_to_rate(a, b):
    p = plot(a, "smaller steps")
    p.draw(N, 0, 10, color="accent", width=1.5)
    for step, y_text, words in ((10, 196, "1 step"), (5, 229, "2 steps"), (1, 262, "10 steps")):
        t, n, pts = 0, 100.0, [p.at(0, 100)]
        while t < 10:
            t, n = t + step, n * (1 + R * step)
            pts.append(p.at(t, n))
        assert round(n) == {10: 200, 5: 225, 1: 259}[step]
        a.path(pts, width=0.9, dash={10: "dotted", 5: "dashed", 1: "solid"}[step])
        if step > 1:
            for q in pts[1:]:
                a.point(q, r=1.4)
        end_label(a, p, n, y_text, words)
    end_label(a, p, N(10), 296, "curve")
    p = plot(b, "slopes from day 0")
    p.draw(N, 0, 10, color="accent", width=1.5)
    for days, slope, y_text in ((10, 17.2, 272), (5, 13.0, 230), (0, 10, 196)):
        m = (N(days) - 100) / days if days else R * 100
        assert abs(m - slope) < 0.05
        b.path([p.at(0, 100), p.at(10, 100 + 10 * m)], width=0.9, dash={10: "dotted", 5: "dashed", 0: "solid"}[days])
        if days:
            b.point(p.at(days, N(days)), r=1.7)
        end_label(b, p, 100 + 10 * m, y_text, f"slope {slope:.1f}" if days else "slope 10")
    b.point(p.at(0, 100), r=1.7)
