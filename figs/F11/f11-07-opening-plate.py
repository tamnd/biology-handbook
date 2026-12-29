"""F11, Chapter 7, fig:opening-plate. Three weeks on a line, with the post of 1984 on day fourteen [@warnock1984]."""

from _f11_07 import CODE, ball, disc, hollow, mid, one_cell, post, tint, w, words  # noqa: F401
from bhb.figlib import figure

X0, DAY, Y = 0.38, 0.213, 1.08


def at(day):
    return X0 + DAY * day


@figure("f11-07-opening-plate", size=(w(1), 2.85), aspect="equal",
        alt="A line of days from 0 to 21. Above it: day 0 one round cell, day 3 a ball of cells, day 6 a hollow ball, "
            "day 15 an oval disc with a streak. A tall double post on day 14 reads: the line of 1984. The days to its "
            "left are shaded, may be kept in a laboratory, and to its right white, may not. Two marks below show other "
            "proposals: day 13, the end of attaching, and day 17, the first sign of nerves.")
def opening_plate(c):
    c.path([(at(0) - 0.3, Y), (at(14), Y), (at(14), 2.4), (at(0) - 0.3, 2.4)], closed=True, color=None,
           fill=tint("series5", 0.82))
    c.segment((at(0) - 0.3, Y), (at(21) + 0.38, Y), color="ink", width=1.4, arrow="->")
    for day in range(22):
        big = day in (0, 3, 6, 13, 14, 15, 17, 21)
        c.segment((at(day), Y), (at(day), Y - (0.08 if big else 0.045)), color="ink", width=0.9)
        if big:
            mid(c, at(day), Y - 0.17, str(day))
    for draw, day, lines in ((one_cell, 0, ("one cell",)), (ball, 3, ("a ball", "of cells")), (hollow, 6, ("a hollow", "ball"))):
        draw(c, at(day), 1.42)
        c.segment((at(day), Y), (at(day), 1.2), color="muted", width=0.7)
        words(c, at(day), 1.92 if len(lines) == 2 else 1.755, lines, pos="center")
    disc(c, at(16.4), 1.46)
    c.segment((at(15), Y), (at(16.4) - 0.06, 1.24), color="muted", width=0.7)
    mid(c, at(16.4), 1.82, "a streak")
    mid(c, at(10.2), 1.55, ("may be kept in", "a laboratory"))
    mid(c, at(19.6), 1.5, "may not")
    post(c, at(14), Y - 0.02, 2.46, gap=0.06)
    c.rounded_rect(at(14) - 0.68, 2.46, at(14) + 0.68, 2.76, 0.05, color="ink", width=1.4, fill="white")
    mid(c, at(14), 2.61, "the line of 1984")
    for day, x, lines in ((13, at(12.2), ("the end of", "attaching")), (17, at(17.8), ("the first sign", "of nerves"))):
        c.segment((at(day), 0.52), (at(day), 0.78), color="ink", width=1.3, arrow="->")
        words(c, x, 0.39, lines, pos="center")
    words(c, 0.08, 0.68, "days after fertilisation")
    words(c, 0.9, 0.39, "other proposals:")
