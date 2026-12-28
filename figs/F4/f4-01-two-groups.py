"""F4, Chapter 1, fig:two-groups. The plan of a fair test. One pool of alike seedlings splits into a treatment group,

which gets the food, and a comparison group, which gets everything else the same. The one difference going in is
the food, so the difference in height coming out belongs to the food.
"""

from _f4_fair import fork, frame, ruler, say, spoon, tray, w
from bhb.figlib import figure

ALT = ("A diagram of a fair test. At the top, one pool of seedlings, all alike, is split by a downward fork into two"
       " groups of equal size. The left group is labelled treatment and receives a spoon of plant food, drawn as a"
       " small spoon. The right group is labelled comparison and receives everything the treatment group receives"
       " except the food, drawn as the same spoon crossed out. Below each group a tray of equal seedlings shows the"
       " same soil, the same water and the same light for both. At the bottom a ruler measures the final height of"
       " each group, and a two-headed arrow between the two heights is labelled the difference belongs to the food. A"
       " side note reads one thing differs, everything else is held the same.")

SIZE = (w(0.85), 3.6)


@figure("f4-01-two-groups", size=SIZE, aspect="equal", alt=ALT)
def two_groups(c):
    wide, _ = frame(c, *SIZE)
    mid = wide / 2
    left, right = mid - 14.0, mid + 14.0

    say(c, mid, 33.6, "one pool of alike seedlings")
    say(c, 0, 31.0, "one thing differs,", "all else held the same", pos="right", color="muted")
    tray(c, mid, 27.0, [2.4] * 6, half=5.2, deep=1.6)
    fork(c, mid, 26.8, left, right, 23.6)

    for x, name, fed, words, grown in ((left, "treatment", True, "food", 6.2),
                                       (right, "comparison", False, "no food", 4.0)):
        say(c, x, 22.2, name)
        spoon(c, x - 2.6, 19.5, food=fed)
        say(c, x + 0.6, 19.5, words, pos="right")
        tray(c, x, 12.8, [2.4] * 4, half=3.8, deep=1.6)
        c.segment((x, 12.4), (x, 10.2), color="muted", width=1.0, arrow="->")
        tray(c, x, 0.8, [grown] * 4, half=3.8, deep=1.6)
    say(c, mid, 14.6, "same soil, water, light")
    ruler(c, left + 4.9, 0.8, 9.8)
    ruler(c, right - 6.0, 0.8, 9.8)
    say(c, mid, 8.2, "measure the height", color="muted")
    c.segment((left + 7.0, 6.3), (right - 7.0, 6.3), color="accent", width=1.3, arrow="<->")
    say(c, mid, 4.4, "the difference", "belongs to the food")
