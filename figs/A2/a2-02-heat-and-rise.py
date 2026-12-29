"""A2, Chapter 2, fig:a2-02-heat-and-rise. The rise of the core after 60 minutes of cycling against the heat made, from the abstract of Jay and
others 2011, with the line of the model: the load is the heat above 80 W, 78 kg at 3.0 kJ/(kg K), and k + g = 8 per hour."""

from _a2_02 import CODE, Plot, say, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A graph of the rise of core temperature in degrees against the heat made in watts. Four points with vertical bars: two close together near 540 watts and 0.87 degrees, one at 600 watts and 0.89, one at 834"
       " watts and 1.43. A straight line starts at zero rise at 80 watts and passes near all four points. Filled marks are the fit men, open marks the less fit men.")
FIT = ((542, 0.87, 0.15), (834, 1.43, 0.28))
LESS = ((535, 0.87, 0.18), (600, 0.89, 0.19))


def rise(h):
    return (h - 80) * 3.6 / (78 * 3.0) / 8


@figure("a2-02-heat-and-rise", size=(w(0.8), 2.75), alt=ALT)
def heat(c):
    assert abs(rise(834) - 1.45) < 0.005 and abs(rise(600) - 1.0) < 0.005
    c.view(0, w(0.8), 0, 2.75)
    p = Plot(c, (0.46, 4.0, 0.50, 2.34), (0, 1000), (0, 2.0))
    p.frame((0, 200, 400, 600, 800, 1000), (0, 0.5, 1.0, 1.5, 2.0), "heat made (watts)", "rise of the core (°C)", fy="{:.1f}")
    p.draw(rise, 80, 1000, color="ink", width=1.0)
    for pts, hollow, shift in ((LESS, True, -0.0), (FIT, False, 0.0)):
        for h, x, s in pts:
            c.path([p.at(h, x - s), p.at(h, x + s)], color="accent", width=1.0)
            for e in (x - s, x + s):
                q = p.at(h, e)
                c.path([(q[0] - 0.03, q[1]), (q[0] + 0.03, q[1])], color="accent", width=1.0)
    for pts, hollow in ((LESS, True), (FIT, False)):
        for h, x, _s in pts:
            c.circle(p.at(h, x), 0.045, fill="white" if hollow else "accent", color="accent", width=1.2)
    say(c, *p.at(812, 1.52), "fit men", pos="left", gap=0)
    say(c, *p.at(640, 0.80), "less fit men", pos="right", gap=0)
    say(c, *p.at(250, 0.24), "the model", pos="right", gap=3)
