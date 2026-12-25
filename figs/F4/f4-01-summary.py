"""F4, Chapter 1, fig:summary. The chapter on one picture. One pool splits into two groups that differ in one thing

and are alike in all else; the difference in the measure belongs to that one thing; and a side warning marks the
tangle, cut by holding a cause the same or by letting chance split the groups.
"""

from _f4_01 import CODE, ruler, spoon, tray, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A single picture of a fair question. In the middle, one pool of alike units splits into two groups. An arrow"
       " to the left group is labelled the one thing that differs, and the two groups are marked alike in all else."
       " Below, the two groups lead to a measure, a ruler, and a two-headed arrow between the results is labelled"
       " the difference belongs to the one thing. To the side, a small warning marks a tangle, where a second arrow"
       " reaches the result from outside, with the note hold it the same or let chance split the groups. A banner"
       " across the top reads name the comparison, change one thing, name the measure.")

LX, RX = 3.0, 6.6


def warning(c, x, y, s=0.5):
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)],
             color="accent", width=1.1, closed=True)
    c.text((x, y - 0.2), "!", pos="center", size="footnotesize", color="accent")


@figure("f4-01-summary", size=(w(0.7), 3.4), aspect="equal", alt=ALT)
def summary(c):
    c.text((5.0, 9.6), "name the comparison, change one thing, name the measure",
           pos="center", size="scriptsize")

    tray(c, 4.8, 8.0, n=4, h=0.8)
    c.path([(4.8, 7.3), (LX, 6.5)], color="muted", width=1.0, arrow="->")
    c.path([(4.8, 7.3), (RX, 6.5)], color="muted", width=1.0, arrow="->")

    tray(c, LX, 5.2, n=3, h=1.0)
    spoon(c, LX, 6.7, crossed=False)
    tray(c, RX, 5.2, n=3, h=1.0)
    spoon(c, RX, 6.7, crossed=True)
    c.text((1.6, 6.8), "the one thing", pos="right", size="scriptsize", color="mutedtext")
    c.text((1.6, 6.3), "that differs", pos="right", size="scriptsize", color="mutedtext")
    c.text((4.8, 3.9), "alike in all else", pos="center", size="scriptsize", color="mutedtext")

    ruler(c, LX, 2.6)
    ruler(c, RX, 2.6)
    c.path([(LX + 1.1, 1.8), (RX - 1.1, 1.8)], color="ink", width=1.0, arrow="<->")
    c.text((4.8, 1.1), "the difference belongs to the one thing", pos="center", size="scriptsize")

    warning(c, 9.0, 5.2)
    c.path([(9.0, 4.5), (RX + 1.1, 2.9)], color="mutedtext", width=0.9, dash="dashed", arrow="->")
    c.text((9.3, 4.0), "a tangle:", pos="left", size="scriptsize", color="mutedtext")
    c.text((9.3, 3.5), "hold it the same, or", pos="left", size="scriptsize", color="mutedtext")
    c.text((9.3, 3.0), "let chance split the groups", pos="left", size="scriptsize", color="mutedtext")
