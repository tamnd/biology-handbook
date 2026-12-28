"""A1, Chapter 14, fig:a1-14-summary (summary.md). The chapter on one page: the row, the word fish, the limb, and life on land and back."""

from _a1_03 import animal
from _a1_14 import CLEAR, CODE, GREY, dolphin, flat, limb_mark, line, pond_egg, row, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6


@figure("a1-14-summary", size=(W, H), aspect="equal",
        alt="Four fields. The row: vertebrae with discs; bends, keeps its length, carries. The word fish: a small tree of salmon, lungfish and cow, with a bracket round the first two and the"
            " lungfish joined to the cow. The limb: one bone, two bones, many bones; fin, leg, wing. On land, and back: an egg with a pond; a hen: feathers, heat; a cat: hair, milk, heat; a"
            " dolphin: back in the water.")
def summary(c):
    c.view(0, W, 0, H)
    m, h = 2.5, 1.85
    c.segment((m, 0.06), (m, H - 0.06), color="muted", width=0.8)
    c.segment((0.04, h), (W - 0.04, h), color="muted", width=0.8)
    for x, y, t in ((0.05, H - 0.14, "The row"), (m + 0.13, H - 0.14, "The word fish"), (0.05, h - 0.17, "The limb"), (m + 0.13, h - 0.17, "On land, and back")):
        say(c, x, y, "\\textbf{" + t + "}", pos="right")
    row(c, 1.22, 2.95, 1.9, n=6, high=0.24, sag=0.12, disc="series2")
    say(c, 1.22, 2.45, ["bends, keeps its length,", "carries"])
    # the word fish
    xs, top = (3.1, 3.95, 4.8), 2.64
    for x, n, s in zip(xs, ("salmon", "lungfish", "cow"), (0.62, 0.66, 0.52), strict=True):
        flat(c, n, x, top + 0.26, s)
        say(c, x, top + 0.12, n)
    line(c, (xs[1], top), (xs[1], 2.36), (xs[2], 2.36), (xs[2], top))
    x = (xs[1] + xs[2]) / 2
    line(c, (xs[0], top), (xs[0], 2.1), (x, 2.1), (x, 2.36))
    line(c, ((xs[0] + x) / 2, 2.1), ((xs[0] + x) / 2, 1.96))
    line(c, (2.75, 3.12), (2.75, 3.2), (4.3, 3.2), (4.3, 3.12), color="series1", width=1.6)
    # the limb
    limb_mark(c, 0.42, 1.42, 1.15)
    for y, t in ((1.22, "one"), (0.76, "two"), (0.4, "many")):
        say(c, 0.78, y, t, pos="right")
    say(c, 1.85, 1.0, ["fin,", "leg,", "wing"])
    # on land, and back
    pond_egg(c, 2.98, 1.12, 0.28, 0.21, width=0.7, yolk="series2")
    say(c, 3.34, 1.12, "a pond", pos="right")
    animal(c, "hen", 4.12, 0.94, 0.4)
    say(c, 4.38, 1.2, ["feathers,", "heat"], pos="right")
    animal(c, "cat", 2.98, 0.3, 0.46)
    say(c, 3.34, 0.52, ["hair, milk,", "heat"], pos="right")
    dolphin(c, 4.25, 0.62, 0.66, width=0.7)
    say(c, 4.6, 0.38, ["back in", "the water"])
