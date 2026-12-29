"""F5, Chapter 5, fig:f5-05-slope-test. The slope of the rate at a fixed point, and what it does to a small gap."""

import math

from _f5_05 import CODE, Plot, pond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels. Panel a: the arch of the pond with a short straight line laid on it at 0, rising, beside an open"
       " circle, and one at 800, falling, beside a filled circle. Panel b: two curves of the gap against time in months"
       " from 0 to 8. One starts at minus 40 and shrinks towards zero. One starts at 5 and grows to 37 in four months.")


@figure("f5-05-slope-test", size=(w(1), 2.7), panels=2, cols=2, alt=ALT)
def slope_test(a, b):
    for c in (a, b):
        c.view(0, 2.52, 0, 2.3)
    a.caption = "the slope"
    p = Plot(a, (0.42, 2.36, 0.42, 1.9), (0, 1000), (-130, 130))
    p.frame((0, 400, 800), (-100, 0, 100), "snails", "snails per month")
    p.line([(0, 0), (1000, 0)], color="muted", width=0.6)
    p.draw(pond, 0, 1000, color="muted", width=1.0)
    p.line([(0, 0), (190, 95)], width=1.8)
    p.line([(660, 70), (940, -70)], width=1.8)
    p.rest(0, 0, stable=False)
    p.rest(800, 0)
    a.text(p.at(120, 112), "$+0.5$", pos="right", gap=0, color="ink")
    a.text(p.at(800, 48), "$-0.5$", pos="right", gap=0, color="ink")

    b.caption = "a small gap"
    p = Plot(b, (0.42, 2.36, 0.42, 1.9), (0, 8), (-45, 45))
    p.frame((0, 2, 4, 6, 8), (-40, -20, 0, 20, 40), "months", "gap in snails")
    p.line([(0, 0), (8, 0)], color="muted", width=0.6)
    p.draw(lambda t: -40 * math.exp(-0.5 * t), 0, 8)
    p.draw(lambda t: 5 * math.exp(0.5 * t), 0, 4.1, dash="dashed")
    b.text(p.at(4.5, 30), "\\strut near 0", pos="right", gap=0, color="ink")
    b.text(p.at(2.9, -21), "\\strut near 800", pos="right", gap=0, color="ink")
