"""F1, Chapter 10, fig:food-to-power. A day's food of about two thousand kilocalories, spread over the day, is the

same as a steady output of about one hundred watts.
"""

from _f1_10 import CODE, bulb, plate, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-10-food-to-power", size=(w(0.85), 2.0), aspect="auto",
        alt="On the left a plate of food labelled two thousand kilocalories. An arrow leads right to a glowing bulb"
            " labelled one hundred watts. Along the arrow a calculation reads two thousand kilocalories is about"
            " eight point four million joules, divided by eighty-six thousand four hundred seconds, is about"
            " ninety-seven watts. A day's food spread over the day is a steady output of about one hundred watts.")
def food_to_power(c):
    plate(c, 2.0, 2.4, s=0.95)
    c.text((2.0, 1.3), "a day's food", pos="below", size="footnotesize")
    c.text((2.0, 0.85), "2000 kcal", pos="below", size="footnotesize", color="mutedtext")

    c.path([(3.7, 2.5), (9.2, 2.5)], color="ink", width=1.1, arrow="->")
    c.text((6.4, 3.25), "2000 kcal = 8.4 MJ", pos="above", size="footnotesize")
    c.text((6.4, 2.95), "over 86400 s", pos="above", size="footnotesize", color="mutedtext")
    c.text((6.4, 2.35), "= 97 W", pos="below", size="footnotesize")

    bulb(c, 11.0, 2.7, s=0.8, glow=True)
    c.text((11.0, 1.3), "steady output", pos="below", size="footnotesize")
    c.text((11.0, 0.85), "about 100 W", pos="below", size="footnotesize", color="mutedtext")
