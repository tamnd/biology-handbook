"""E1, Chapter 11, fig:e1-11-summary (summary.md). The chapter on one page: kin, strangers, and wholes made of parts."""

from _e1_11 import CODE, GREY, PALE, WARM, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure


@figure("e1-11-summary", size=(w(1), 9.1 / 2.54), aspect="equal",
        alt="A picture in three rows. Top row, help to kin: a helper, an arrow with r times b, a relative, and the words"
            " helping spreads when r b is more than c; beside it a scale of relatedness with self at 1, full sibling at"
            " one half, half sibling at one quarter, cousin at one eighth and stranger at 0. Middle row, help between"
            " strangers: two circles joined by two arrows, and three checks: leave, punish, feed less. Bottom row,"
            " wholes made of parts: three boxes for genes in a genome, cells in a body and members in a nest, each with"
            " one dark part, and what holds the dark part down: fair draw, guards, policing.")
def summary(c):
    sheet(c, 13.4, 9.1)
    for y in (5.35, 3.0):
        c.segment((0, y), (13.4, y), color="light", width=0.9)
    words(c, 0.0, 8.8, "help to kin", pos="right")
    for x, name, fill in ((1.1, "helper", "accent"), (5.3, "relative", WARM)):
        c.circle((x, 7.4), 0.42, fill=fill, width=1.1)
        words(c, x, 6.7, name)
    c.arrow((1.7, 7.4), (4.75, 7.4), width=1.6)
    c.label((3.2, 7.72), "r b", pos="center")
    words(c, 3.2, 5.95, "helping spreads when $rb > c$", color="accent")
    line = 8.7

    def y(r):
        return 5.68 + 3.05 * r

    c.segment((line, y(0)), (line, y(1)), width=1.2)
    for r, num, name in ((1, "1", "self"), (0.5, r"1/2", "full sibling"), (0.25, r"1/4", "half sibling"),
                         (0.125, r"1/8", "cousin"), (0, "0", "stranger")):
        c.segment((line - 0.1, y(r)), (line + 0.1, y(r)), width=1.2)
        c.label((line - 0.2, y(r)), num, pos="left", size="small")
        words(c, line + 0.25, y(r), name, pos="right")
    words(c, 0.0, 5.0, "help between strangers", pos="right")
    for x in (2.1, 5.3):
        c.circle((x, 3.95), 0.42, fill=PALE if x < 3 else "white", width=1.1)
    c.arrow((2.65, 4.12), (4.75, 4.12), width=1.5)
    c.arrow((4.75, 3.78), (2.65, 3.78), width=1.5)
    for i, name in enumerate(("leave", "punish", "feed less")):
        yy = 4.75 - 0.6 * i
        c.path([(7.6, yy), (7.7, yy - 0.12), (7.92, yy + 0.16)], color="accent", width=1.6)
        words(c, 8.15, yy, name, pos="right")
    words(c, 0.0, 2.65, "wholes made of parts", pos="right")
    for x, name, check in ((2.1, "genes in a genome", "fair draw"), (6.7, "cells in a body", "guards"),
                           (11.3, "members in a nest", "policing")):
        for i in range(5):
            box(c, x - 1.25 + 0.5 * i, 1.35, x - 0.75 + 0.5 * i, 1.85, fill="accent" if i == 3 else GREY)
        words(c, x, 1.02, name)
        words(c, x, 0.4, check, color="accent")
