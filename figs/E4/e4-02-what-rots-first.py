"""E4, Chapter 2, fig:e4-02-what-rots-first (02-what-rots-first.md). The larva of a lamprey at four times in a box of water at
25 degrees Celsius. Drawn from the description of the stages in sansom2011; the body is drawn thicker than in life."""

from _e4_02 import larva, lead, say, w
from bhb.figlib import figure

W, H = w(1), 3.55


@figure("e4-02-what-rots-first", size=(W, H), aspect="equal",
        alt="Four drawings of the larva of a lamprey, one under the other. Start: a long body with an eye, a row of seven gill openings, muscle blocks, a red rod along the back and a fin round the tail. After 11 days: the gill"
            " region has fallen in. After 90 days: the whole head is missing. After 130 days: the lower side and the fins are missing too, and a strip with muscle blocks and the red rod is left.")
def rots(c):
    c.view(0, W, 0, H)
    x, s = 1.0, 4.05
    rows = [(2.86, "start", {}), (2.02, "11 days", dict(gills=False)), (1.24, "90 days", dict(gills=False, head=False)), (0.46, "130 days", dict(gills=False, head=False, fins=False, belly=False))]
    for y, t, how in rows:
        larva(c, x, y, s, **how)
        say(c, 0.04, y, t, pos="right")
    y = 2.86
    say(c, 1.28, 3.39, "eye")
    lead(c, (1.28, 3.29), (1.285, y + 0.13))
    say(c, 1.82, 3.39, "gills")
    lead(c, (1.8, 3.29), (1.62, y + 0.05))
    say(c, 3.0, 3.39, "stiff rod in the back")
    lead(c, (3.0, 3.29), (3.0, y + 0.12))
    say(c, 4.62, 3.39, "fin")
    lead(c, (4.62, 3.29), (4.62, y + 0.27))
    say(c, 2.9, 2.48, "muscle blocks")
    lead(c, (2.9, 2.58), (2.9, y - 0.14))
    say(c, 1.4, 1.69, "the gills fall in")
    say(c, 1.02, 0.9, "the head is lost", pos="right")
    say(c, 2.9, 0.12, "the belly side and the fins are lost")
