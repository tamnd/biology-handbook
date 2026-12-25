"""F4, Chapter 3, fig:blinding. An open reading against a blind one. In the open study the measurer knows the

group; in the blind study the pots carry only code numbers, so the group cannot colour the reading.
"""

from _f4_03 import CODE, bubble, eye, person, smallpot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two rows compare an open study and a blind study. The top row, labelled open, shows a measurer looking at a"
       " plant, with a thought bubble reading this one had the food, so the number the measurer writes is swayed by"
       " the knowledge of the group. The bottom row, labelled blind, shows the same measurer looking at a plant"
       " whose pot is marked only with a code number, with a thought bubble reading pot seven, and the measurer"
       " cannot tell which group the plant is in, so the number is read on what is seen and nothing else. A note to"
       " the side reads hide the group behind a code, so a hope for the treatment cannot colour the reading.")


@figure("f4-03-blinding", size=(w(0.85), 3.2), aspect="equal", alt=ALT)
def blinding(c):
    # open row
    c.text((0.8, 8.4), "open", pos="left", size="footnotesize")
    person(c, 2.0, 6.6)
    eye(c, 2.5, 7.2, r=0.22, barred=False)
    smallpot(c, 5.4, 6.6)
    bubble(c, 3.9, 8.2, 1.3, 0.5, 2.3, 7.3)
    c.text((3.9, 8.2), "this one had the food", pos="center", size="scriptsize", color="mutedtext")
    # blind row
    c.text((0.8, 3.6), "blind", pos="left", size="footnotesize")
    person(c, 2.0, 1.8)
    eye(c, 2.5, 2.4, r=0.22, barred=True)
    smallpot(c, 5.4, 1.8)
    c.rounded_rect(5.0, 1.2, 5.8, 1.6, 0.05, color="ink", width=0.9)
    c.text((5.4, 1.4), "7", pos="center", size="scriptsize")
    bubble(c, 3.9, 3.4, 1.0, 0.45, 2.3, 2.5)
    c.text((3.9, 3.4), "pot seven", pos="center", size="scriptsize", color="mutedtext")
    c.segment((0.5, 4.6), (8.6, 4.6), color="mutedtext", width=0.7, dash="dashed")
    c.text((8.0, 2.6), "hide the group", pos="center", size="scriptsize", color="mutedtext")
    c.text((8.0, 2.15), "behind a code", pos="center", size="scriptsize", color="mutedtext")
