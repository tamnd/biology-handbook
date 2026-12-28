"""F1, Chapter 10, fig:food-to-power. A day's food of about two thousand kilocalories, spread over the day, is the
same as a steady output of about one hundred watts.
"""

from _f1_10 import CODE, bulb, plate, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-10-food-to-power", size=(w(0.85), 1.35), aspect="equal",
        alt="On the left a plate holds a day's food, labelled two thousand kilocalories. An arrow leads to the"
            " right, where a bulb glows steadily, labelled one hundred watts. Along the arrow a short"
            " calculation reads two thousand kilocalories equals about eight point four million joules, divided"
            " by eighty-six thousand four hundred seconds in a day, equals about ninety-seven watts. The picture"
            " shows that a whole day's food, spread evenly over the day, is the same as a steady output of about"
            " one hundred watts.")
def food_to_power(c):
    # the unit of the canvas is one inch
    plate(c, 0.55, 0.75, s=0.36)
    c.text((0.55, 0.32), "\\strut a day's food", pos="center", size="footnotesize")
    c.text((0.55, 0.13), "\\strut 2000 kcal", pos="center", size="footnotesize", color="mutedtext")
    c.segment((1.2, 0.77), (3.2, 0.77), color="ink", width=1.1, arrow="->")
    c.text((2.2, 1.12), "\\strut 2000 kcal = 8.4 MJ", pos="center", size="footnotesize")
    c.text((2.2, 0.93), "\\strut over 86400 s", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.2, 0.61), "\\strut = 97 W", pos="center", size="footnotesize")
    bulb(c, 3.85, 0.9, s=0.24, glow=True)
    c.text((3.85, 0.32), "\\strut steady output", pos="center", size="footnotesize")
    c.text((3.85, 0.13), "\\strut about 100 W", pos="center", size="footnotesize", color="mutedtext")
