"""F5, Chapter 5, fig:f5-05-nullcline-strip. The four drawings of a phase plane, for the made-up bulb."""

from _f5_05 import CODE, Plot, bulb, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four copies of one plane with leaves to the right and roots upwards. Panel a: a steep line from 4 on the lower"
       " edge, with upright arrows that point up to the left of the crossing and down to the right of it. Panel b: a flat"
       " rising line from 1 on the left edge, with level arrows that point right before the crossing and left after it."
       " Panel c: both lines, a filled circle where they cross at 6 and 4, and one slanted arrow in each of the four"
       " fields. Panel d: the same lines with three paths that end at the circle.")
PANELS = 4
WORDS = ("the leaves stand still", "the roots stand still", "one arrow in each field", "follow the arrows")


@figure("f5-05-nullcline-strip", size=(w(1), 3.6), panels=4, cols=2, alt=ALT)
def strip(*cs):
    for k, c in enumerate(cs):
        c.view(0, 2.52, 0.02, 1.52)
        c.caption = WORDS[k]
        p = Plot(c, (0.36, 2.36, 0.24, 1.2), (0, 10), (0, 8))
        p.frame((0, 2, 4, 6, 8), (0, 4, 8), "", "")
        c.text((0.44, 1.42), "\\strut roots", pos="right", gap=0)
        c.text((2.5, 0.125), "\\strut leaves", pos="left", gap=0)
        if k != 1:
            p.line([(4, 0), (8, 8)], width=1.4)
        if k != 0:
            p.line([(0, 1), (10, 6)], width=1.4, dash="dashed")
        if k == 0:
            for x in (4.6, 5.3, 6.7, 7.4):
                p.wind(bulb, x, 2 * x - 8, length=0.24, color="accent", width=1.3)
        if k == 1:
            for x in (1.5, 3.3, 7.6, 9.2):
                p.wind(bulb, x, 1 + 0.5 * x, length=0.26, color="accent", width=1.3)
        if k == 2:
            for x, y in ((2.6, 1.1), (8.3, 2.4), (9.1, 7.1), (3.6, 5.2)):
                p.wind(bulb, x, y, length=0.3, color="accent", width=1.5)
        if k == 3:
            for s in ((2, 1), (9, 1), (2, 7)):
                p.flow(run(bulb, s, 9)[::5], heads=(0.45,), width=1.3)
                c.point(p.at(*s), color="accent", r=1.7)
        if k > 1:
            p.rest(6, 4)
