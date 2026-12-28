"""F4, Chapter 3, fig:blinding. An open reading against a blind one. In the open study the measurer knows the

group; in the blind study the pots carry only code numbers, so the group cannot colour the reading.
"""

from _f4_fair import box, frame, person, pot, ruler, say, w
from bhb.figlib import figure

ALT = ("Two rows compare an open study and a blind study. The top row, labelled open, shows a measurer looking at a"
       " plant whose pot is marked fed, with a thought bubble reading this one had the food, so the number the"
       " measurer writes is swayed by the knowledge of the group. The bottom row, labelled blind, shows the same"
       " measurer looking at a plant whose pot is marked only with a code number, with a thought bubble reading pot"
       " seven, and the measurer cannot tell which group the plant is in, so the number is read on what is seen and"
       " nothing else. Notes to the side read the group can sway the number for the open study, and for the blind"
       " study hide the group behind a code, so a hope for the treatment cannot colour the reading.")

SIZE = (w(0.85), 3.2)


@figure("f4-03-blinding", size=SIZE, aspect="equal", alt=ALT)
def blinding(c):
    wide, _ = frame(c, *SIZE)
    rows = ((16.4, "open", "fed", "this one had the food", ("the group can", "sway the number")),
            (0.8, "blind", "7", "pot seven", ("hide the group", "behind a code")))
    for y, study, tag, thought, note in rows:
        c.segment((1.0, y), (28.0, y), color="muted", width=0.9)
        say(c, 0.2, y + 12.2, study, pos="right", color="muted")
        person(c, 5.0, y, h=8.0)
        # the thought, over the head of the measurer
        box(c, 8.0, y + 10.4, 24.4, y + 13.6, width=0.9, r=1.5)
        say(c, 16.2, y + 12.0, thought)
        c.circle((6.5, y + 9.1), 0.28, width=0.8, fill="white")
        c.circle((7.5, y + 10.1), 0.42, width=0.8, fill="white")
        # the plant, and what its pot says about it
        c.segment((6.7, y + 6.8), (19.4, y + 6.2), color="muted", width=0.9, dash="dashed", arrow="->")
        pot(c, 21.2, y, h=4.6, half=2.6, deep=2.8, tag=tag, color="accent")
        ruler(c, 25.0, y, y + 8.0)
        say(c, 30.0, y + 6.6, *note, pos="right")
    c.segment((0.2, 15.3), (wide - 0.2, 15.3), color="light", width=0.8)
