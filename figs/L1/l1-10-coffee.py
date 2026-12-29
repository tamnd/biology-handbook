"""L1, Chapter 10, fig:l1-10-coffee (section 4). Coffee at three distances from a forest and what extra pollen adds.
Numbers: Ricketts and others (2004): no effect near and at the middle distance; far 1.115 x 1.083 = 1.208."""

from _l1_10 import CODE, bee, coffee, forest_tree, lines, rect, say, tint, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1
FAR = 1.115 * 1.083
G = 1.62


@figure("l1-10-coffee", size=(W, H), aspect="equal",
        alt="On the left forest trees, then three coffee shrubs at at most 100 metres, 700 to 800 metres and 1,400 to 1,600 metres from the forest. Many bees at the trees and the first shrub, two at the second, one"
            " at the third. Below, bars for the harvest with bees only and with extra pollen: no gain, no gain and plus 21 percent.")
def chart(c):
    c.view(0, W, 0, H)
    c.segment((0.05, G), (W - 0.05, G), color="ink", width=1.0)
    for x, s in ((0.42, 1.12), (0.94, 1.02), (0.68, 1.36)):
        forest_tree(c, x, G, s)
    for x in (1.82, 3.16, 4.52):
        coffee(c, x, G, 0.92)
    for x, y, m in ((1.36, 2.90, False), (1.50, 2.62, False), (1.72, 2.86, True), (2.20, 2.70, True), (1.48, 2.34, False), (2.86, 2.76, False), (3.52, 2.60, True), (4.80, 2.72, True)):
        bee(c, x, y, 0.21, width=0.6, mirror=m)
    say(c, 0.68, G - 0.17, "forest")
    for x, t in ((1.82, "at most 100 m"), (3.16, "700 to 800 m"), (4.52, "1,400 to 1,600 m")):
        say(c, x, G - 0.17, t)
    base, unit = 0.10, 0.72
    for x, v, t in ((1.82, 1.0, "no gain"), (3.16, 1.0, "no gain"), (4.52, FAR, "+21\\%")):
        rect(c, x - 0.30, base, x - 0.03, base + unit, fill="white", color="ink", width=0.9)
        rect(c, x + 0.03, base, x + 0.30, base + unit * v, fill=tint("accent", 0.35), color="accent", width=0.9)
        say(c, x, base + unit * v + 0.15, t, color="accent" if v > 1 else "ink")
        c.segment((x - 0.42, base), (x + 0.42, base), color="ink", width=0.9)
    rect(c, 0.08, 0.92, 0.22, 1.06, fill="white", color="ink", width=0.9)
    say(c, 0.28, 0.99, "bees only", pos="right")
    rect(c, 0.08, 0.58, 0.22, 0.72, fill=tint("accent", 0.35), color="accent", width=0.9)
    lines(c, 0.28, 0.65, ["with extra", "pollen"], pos="right")
