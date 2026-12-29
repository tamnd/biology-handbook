"""F7, Chapter 3, fig:f7-03-takeover. The share of a fast line, from one cell in a million."""

import numpy as np
from _f7_03 import CODE, dish, inch, lines, say  # noqa: F401
from bhb.figlib import figure

LEAD = 1 / (1 / 20 - 1 / 30)  # hours in which the lead doubles
assert abs(LEAD - 60) < 1e-9


def share(weeks):
    r = 1e-6 * 2 ** (weeks * 168 / LEAD)
    return r / (1 + r)


@figure(
    "f7-03-takeover",
    size=(5.29, 3.5),
    alt=(
        "The share of fast cells from week 0 to week 12. The curve lies near zero until week 4 and crosses the "
        "dashed line at 50 percent a little after week 7. Above it are three dishes with 100 cells: at week 4 all "
        "are pale, at week 6 ten are dark, at week 8 eighty-five."
    ))
def takeover(c):
    inch(c)
    wide, high, top = 4.5, 1.75, 2.42

    def at(w, s):
        return wide * w / 12, high * s

    c.arrow((0, 0), (wide + 0.2, 0), width=0.7)
    c.arrow((0, 0), (0, high + 0.16), width=0.7)
    for w in range(0, 13, 2):
        c.tick(at(w, 0), (0, 1))
        c.label(at(w, 0), f"{w}", pos="below", gap=3, tick=True)
    for s in (0, 50, 100):
        c.tick(at(0, s / 100), (1, 0))
        c.label(at(0, s / 100), rf"{s}\,\%", pos="left", gap=3, tick=True)
    c.segment(at(0, 0.5), at(12.2, 0.5), color="muted", width=1.0, dash="dashed")
    c.curve([at(w, share(w)) for w in np.linspace(0, 12, 200)], width=1.8)
    r = 0.36
    for w, x in ((4, 0.62), (6, 2.05), (8, 3.48)):
        dark = round(100 * share(w))
        assert dark == {4: 0, 6: 10, 8: 85}[w]
        dish(c, x, top, r, dark)
        c.segment((x, top - r - 0.03), at(w, share(w) + 0.035), color="muted", width=0.7)
        c.point(at(w, share(w)), r=2.6)
    c.text((wide / 2, -0.24), "weeks", pos="below")
    lines(c, (0.08, 1.42), "share of|the fast cells", pos="right", align="left", gap=0)
