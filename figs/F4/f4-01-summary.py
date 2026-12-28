"""F4, Chapter 1, fig:summary. The chapter on one picture. One pool splits into two groups that differ in one thing

and are alike in all else; the difference in the measure belongs to that one thing; and a side warning marks the
tangle, cut by holding a cause the same or by letting chance split the groups.
"""

from _f4_fair import box, fork, frame, ruler, say, spoon, tray, w
from bhb.figlib import figure

ALT = ("A single picture of a fair question. At the top, one tray of alike seedlings splits into two groups. The left"
       " group gets a spoon of plant food and the right group gets an empty spoon with a stroke across it, and a"
       " label between them reads the one thing that differs. The two groups are marked alike in all else. Each group"
       " has a ruler beside it to measure the height, and a two-headed arrow between the results is labelled the"
       " difference belongs to the one thing. To the side, a small warning marks a tangle, where a second arrow"
       " reaches the result from outside, with the note hold it the same, or let chance split the groups. A banner"
       " across the top reads name the comparison, change one thing, name the measure.")

SIZE = (w(0.7), 3.5)
LEFT, POOL, RIGHT = 4.9, 12.6, 20.3


@figure("f4-01-summary", size=SIZE, aspect="equal", alt=ALT)
def summary(c):
    wide, high = frame(c, *SIZE)
    box(c, 0.1, high - 3.0, wide - 0.1, high - 0.1)
    say(c, wide / 2, high - 1.55, "name the comparison, change one thing, name the measure")

    # one pool, two groups, one difference
    tray(c, POOL, 24.6, [2.6] * 4, half=3.6, deep=1.6)
    fork(c, POOL, 24.4, LEFT, RIGHT, 20.2)
    say(c, POOL, 21.0, "the one thing", "that differs")
    for x, fed, grown in ((LEFT, True, 5.6), (RIGHT, False, 3.6)):
        spoon(c, x - 0.4, 17.6, food=fed)
        tray(c, x, 6.0, [grown] * 3, half=2.9)
    ruler(c, 0.3, 6.0, 14.0)
    ruler(c, 23.8, 6.0, 14.0)
    say(c, POOL, 11.0, "alike in", "all else")
    c.segment((LEFT, 4.4), (RIGHT, 4.4), color="accent", width=1.3, arrow="<->")
    say(c, POOL, 2.0, "the difference belongs to the one thing")

    # a tangle reaches the result from outside
    tx = 30.4
    c.path([(tx - 1.9, 25.0), (tx + 1.9, 25.0), (tx, 28.3)], width=1.1, closed=True)
    c.segment((tx, 27.0), (tx, 26.2), width=1.1)
    c.point((tx, 25.6), r=0.7)
    say(c, tx, 23.2, "a tangle:", "hold it the same,", "or let chance", "split the groups")
    c.segment((tx, 17.2), (25.4, 11.0), color="muted", width=1.1, dash="dashed", arrow="->")
