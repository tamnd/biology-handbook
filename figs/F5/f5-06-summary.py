"""F5, Chapter 6, fig:f5-06-summary. The chapter in four small pictures."""

import math

from _f5_06 import CODE, Plot, bind, hill, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Four small panels. 1: a curve that rises and bends, half full at K d. 2: a steep jump and then a long slow "
       "slide. 3: a short bar of enzyme beside a long bar of K M and substrate. 4: a gentle and a steep curve "
       "through the same middle, marked 81 times and 3 times.")


@figure("f5-06-summary", size=(w(1), 1.95), panels=4, cols=4, alt=ALT)
def summary(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, 1.24, 0, 1.62)
    p = Plot(a, (0.2, 1.1, 0.34, 1.38), (0, 6), (0, 1))
    p.frame()
    p.level(1.0)
    a.path([p.at(1, 0), p.at(1, 0.5), p.at(0, 0.5)], color="muted", width=0.7, dash="dashed")
    p.draw(bind, 0, 6, color="accent", width=1.5)
    a.label((p.at(1, 0)[0], 0.16), "K_\\mathrm{d}", pos="center")
    a.label((0.08, p.at(0, 0.5)[1]), "\\tfrac12", pos="center")
    a.caption = "half full at $K_\\mathrm{d}$"

    p = Plot(b, (0.2, 1.1, 0.34, 1.38), (0, 1), (0, 1))
    p.frame()
    b.path([p.at(t, (1 - math.exp(-90 * t)) * 0.86 * (1 - t) / (0.25 + 1 - t) * 1.25) for t in
            (i / 500 for i in range(501))], color="accent", width=1.5)
    b.text((0.65, 0.18), "\\strut time")
    b.caption = "jump, then slide"

    for x0, x1, y1, words, fill in ((0.2, 0.42, 0.46, "E_0", "accent"), (0.72, 0.94, 1.45, "K_\\mathrm{M} + S_0", "ink")):
        d.path([(x0, 0.34), (x1, 0.34), (x1, y1), (x0, y1)], closed=True, width=0.9, color=fill, fill=tint(fill, 0.6))
        d.label(((x0 + x1) / 2, 0.18), words, pos="center", color=fill)
    d.segment((0.1, 0.34), (1.12, 0.34), width=0.6)
    d.caption = "the test"

    p = Plot(e, (0.2, 1.1, 0.34, 1.38), (0.02, 50), (0, 1), log=True)
    p.frame()
    p.draw(lambda x: hill(x, 1), 0.02, 50, width=1.1)
    p.draw(lambda x: hill(x, 4), 0.02, 50, color="accent", width=1.5)
    assert round(81 ** 0.25, 9) == 3
    e.label(p.at(0.62, 0.8), "3\\times", pos="left", gap=0, color="accent")
    e.label(p.at(2.6, 0.42), "81\\times", pos="right", gap=0)
    e.text((0.65, 0.18), "\\strut input")
    e.caption = "how steep"
