"""F5, Chapter 5, fig:f5-05-plane-arrows. One arrow from two rates, then a field of arrows, for the made-up bulb."""

from _f5_05 import CODE, Plot, bulb, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels with leaf mass from 0 to 10 grams to the right and root mass from 0 to 8 grams upwards. Panel a: a"
       " point at 2 and 1 with a level part of 2.5 to the right, an upright part of 1, and the arrow that joins them."
       " Panel b: a grid of short arrows that all lean towards a filled circle at 6 and 4. A path with a dot for each"
       " week runs from 2 and 1 to the circle.")
BOX = (0.36, 2.36, 0.42, 1.94)


@figure("f5-05-plane-arrows", size=(w(1), 2.75), panels=2, cols=2, alt=ALT)
def plane_arrows(a, b):
    for c, words in ((a, "one state, one arrow"), (b, "many arrows, one path")):
        c.view(0, 2.52, 0, 2.35)
        c.caption = words
    p = Plot(a, BOX, (0, 10), (0, 8))
    p.frame((0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8), "leaves in grams", "roots in grams")
    a.path([p.at(2, 1), p.at(4.5, 1), p.at(4.5, 2)], color="muted", width=0.9, dash="dashed")
    a.arrow(p.at(2, 1), p.at(4.5, 2), color="accent", width=1.7)
    a.point(p.at(2, 1), r=2.4)
    a.text(p.at(3.25, 0.5), "2.5", color="ink")
    a.text(p.at(4.95, 1.5), "1", color="ink")
    a.text(p.at(1.9, 1.75), "\\strut $(2, 1)$", color="ink", pos="center")

    p = Plot(b, BOX, (0, 10), (0, 8))
    p.frame((0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8), "leaves in grams", "roots in grams")
    z = run(bulb, (2, 1), 12)
    near = [p.at(*q) for q in z]
    for i in range(6):
        for j in range(5):
            x, y = 0.9 + 1.7 * i, 0.8 + 1.6 * j
            q = p.at(x, y)
            if min((q[0] - s) ** 2 + (q[1] - t) ** 2 for s, t in near) ** 0.5 > 0.12:
                p.wind(bulb, x, y, length=0.21, color="muted", width=0.8)
    p.line(z, color="accent", width=1.5)
    for k in range(0, 6):
        b.point(p.at(*z[100 * k]), color="accent", r=1.9)
    p.rest(6, 4)
