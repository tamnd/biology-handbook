"""F6, Chapter 3, fig:f6-03-water-curve (05-a-loop-that-waits.md). A made-up bean takes up water: each hour a tenth of
what is missing. The same rule as in the program c03soak."""

from _f6_03 import bean, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.10
X0, X1, Y0, Y1 = -5.5, 43.0, 168.0, 428.0
SX, SY = (X1 - X0) / W, (Y1 - Y0) / H


def masses(hours):
    out = [200.0]
    for _ in range(hours):
        out.append(out[-1] + 0.1 * (400.0 - out[-1]))
    return out


@figure("f6-03-water-curve", size=(W, H), aspect="auto",
        alt="A graph with the time in hours from 0 to 40 along the bottom and the mass of the bean in mg from 200 to 400 up the side. Points, one for each hour, climb steeply at first and then flatten. A dashed level line at 400 mg is marked "
            "full, and a solid level line at 390 mg is marked stop here. The curve crosses the lower line at hour 29, where the point is marked. A small wrinkled dry bean stands near the start of the curve and a large smooth one near its end.")
def curve(c):
    c.view(X0, X1, Y0, Y1)
    m = masses(40)
    stop = next(i for i, v in enumerate(m) if v >= 390)
    assert stop == 29
    c.axes(0, 40, 200, 410, xlabel="", ylabel="", xticks=[10, 20, 30, 40], yticks=[200, 250, 300, 350, 400], origin=(0, 200), over=2.0)
    say(c, 20, 177, "hours in water")
    say(c, 0.9, 418, "mass, mg", pos="right")
    c.segment((0, 400), (41, 400), color="muted", width=1.0, dash="dashed")
    say(c, 34.5, 411, "full: 400 mg")
    c.segment((0, 390), (41, 390), color="water", width=1.1)
    say(c, 5.8, 378, "stop here: 390 mg", color="water")
    c.segment((stop, 200), (stop, m[stop]), color="muted", width=0.6, dash="dashed")
    say(c, stop + 0.6, 214, "hour 29", pos="right", color="accent")
    for h, v in enumerate(m):
        if h != stop:
            c.point((h, v), r=1.5)
    c.point((stop, m[stop]), r=2.8, color="accent")
    bean(c, 5.8, 218, 0.36, 10, dry=True, sx=SX, sy=SY)
    say(c, 8.2, 218, "dry", pos="right")
    bean(c, 34.8, 335, 0.66, 10, sx=SX, sy=SY)
    say(c, 34.8, 302, "nearly full")
