"""F5, Chapter 1, fig:f5-01-story-strip (02-boxes-and-arrows-for-a-ship.md). From a story to boxes and arrows in five
steps, one panel for each step of the mechanism."""

from _f5_01 import CODE, ILL, NOT_YET, OVER, box, dot, face, flow, push, w  # noqa: F401
from bhb.figlib import figure

PANELS = 5           # one panel for each step of mech:f5-01-story-to-boxes
XS = (0.22, 0.86, 1.5)
NAMES = (("$S$", NOT_YET), ("$I$", ILL), ("$R$", OVER))
Y = 0.5


def three(c):
    for x, (name, colour) in zip(XS, NAMES, strict=True):
        box(c, x, Y, name, colour, wide=0.36, high=0.32)


def moves(c, up=0.27):
    flow(c, (XS[0] + 0.2, Y), (XS[1] - 0.2, Y))
    flow(c, (XS[1] + 0.2, Y), (XS[2] - 0.2, Y))
    c.text(((XS[0] + XS[1]) / 2, Y - up), "\\strut catch")
    c.text(((XS[1] + XS[2]) / 2, Y - up), "\\strut recover")


@figure("f5-01-story-strip", size=(w(1), 2.75), panels=PANELS, cols=3, aspect="equal",
        alt="Five panels. a, the story: a healthy face, a face with a red nose, and a face with a tick. b, the boxes"
            " S, I and R in a row. c, the moves: a solid arrow named catch from S to I and one named recover from I to"
            " R. d, who pushes: a dashed arrow with a plus sign from the box I to the arrow catch. e, the check: five"
            " people in S, two in I and three in R, ten in all.")
def story_strip(a, b, c, d, e):
    for q, words in ((a, "the story"), (b, "the boxes"), (c, "the moves"), (d, "who pushes"), (e, "the check")):
        q.view(0, 1.84, 0.05, 1.05)
        q.caption = words
    for x, state in zip(XS, "SIR", strict=True):
        face(a, x, Y + 0.02, 0.19, state)
    three(b)
    three(c)
    moves(c)
    three(d)
    moves(d)
    push(d, (XS[1], Y + 0.17), (XS[1] - 0.14, Y + 0.36), (XS[0] + 0.34, Y + 0.05), at=(XS[1] - 0.17, Y + 0.36))
    for x, (name, colour), spots in zip(XS, NAMES, (((-0.09, 0.09), (0.09, 0.09), (0, 0), (-0.09, -0.09), (0.09, -0.09)), ((-0.08, 0), (0.08, 0)),
                                                    ((-0.08, -0.05), (0.08, -0.05), (0, 0.08))), strict=True):
        box(e, x, Y + 0.05, "", colour, wide=0.4, high=0.4, light=0.9)
        for p, q in spots:
            dot(e, x + p, Y + 0.05 + q, name[1], r=0.05)
        e.text((x, Y + 0.38), name)
    for x, words in zip((XS[0], (XS[0] + XS[1]) / 2, XS[1], (XS[1] + XS[2]) / 2, XS[2]), ("5", "$+$", "2", "$+$", "3"), strict=True):
        e.text((x, Y - 0.29), words)
