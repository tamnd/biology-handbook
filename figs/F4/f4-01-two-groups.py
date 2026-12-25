"""F4, Chapter 1, fig:two-groups. The plan of a fair test. One pool of alike seedlings splits into a treatment group,

which gets the food, and a comparison group, which gets everything else the same. The one difference going in is
the food, so the difference in height coming out belongs to the food.
"""

from _f4_01 import CODE, ruler, spoon, tray, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A diagram of a fair test. At the top, one pool of seedlings, all alike, is split by a downward fork into two"
       " groups of equal size. The left group is labelled treatment and receives a spoon of plant food, drawn as a"
       " small spoon. The right group is labelled comparison and receives everything the treatment group receives"
       " except the food, drawn as the same spoon crossed out. Below each group a row of equal pots shows the same"
       " soil, the same water and the same light for both. At the bottom a ruler measures the final height of each"
       " group, and a two-headed arrow between the two heights is labelled the difference belongs to the food. A"
       " side note reads one thing differs, everything else is held the same.")

LX, RX = 2.6, 7.4


@figure("f4-01-two-groups", size=(w(0.85), 3.4), aspect="equal", alt=ALT)
def two_groups(c):
    # one pool of alike seedlings at the top
    tray(c, 5.0, 8.6, n=4, h=0.9)
    c.text((5.0, 10.0), "one pool of alike seedlings", pos="center", size="footnotesize")

    # the fork
    c.path([(5.0, 7.7), (LX, 6.8)], color="muted", width=1.0, arrow="->")
    c.path([(5.0, 7.7), (RX, 6.8)], color="muted", width=1.0, arrow="->")

    # treatment group, with food
    tray(c, LX, 5.4, n=3, h=1.1)
    spoon(c, LX, 7.0, crossed=False)
    c.text((LX, 6.4), "treatment", pos="center", size="footnotesize")
    c.text((LX, 7.6), "food", pos="above", size="footnotesize")

    # comparison group, no food
    tray(c, RX, 5.4, n=3, h=1.1)
    spoon(c, RX, 7.0, crossed=True)
    c.text((RX, 6.4), "comparison", pos="center", size="footnotesize")
    c.text((RX, 7.6), "no food", pos="above", size="footnotesize")

    c.text((5.0, 4.0), "same soil, water, light", pos="center", size="footnotesize", color="mutedtext")

    # measure the height of each
    ruler(c, LX, 2.3)
    ruler(c, RX, 2.3)
    c.text((5.0, 2.6), "measure the height", pos="center", size="scriptsize", color="mutedtext")
    c.path([(LX + 1.2, 1.4), (RX - 1.2, 1.4)], color="ink", width=1.0, arrow="<->")
    c.text((5.0, 0.7), "the difference belongs to the food", pos="center", size="footnotesize")

    c.text((0.2, 8.6), "one thing differs,", pos="right", size="scriptsize", color="mutedtext")
    c.text((0.2, 8.1), "all else held the same", pos="right", size="scriptsize", color="mutedtext")
