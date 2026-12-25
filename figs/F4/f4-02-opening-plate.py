"""F4, Chapter 2, fig:opening-plate. Lind's scurvy trial of 1747, drawn as a plate. Twelve alike sailors shared one

place and one diet, and six pairs each took a different cure at the same time. Only the citrus pair recovered, so the
recovery belongs to the fruit.
"""

from _f4_02 import CODE, cup, fruit, person, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A plate in the style of an old ship's log. Across the top, the deck of a sailing ship with twelve bunks drawn"
       " as a row, all under one roof to show one place and one diet. Below, six cups in a line, one for each pair of"
       " sailors, each labelled with its daily cure: cider, elixir of vitriol, vinegar, sea water, a spice paste, and"
       " two oranges and a lemon. Five of the cups are drawn plain. The sixth, the citrus cup, is drawn with fruit and"
       " framed, and an arrow from it points to two standing figures marked recovered, while the other ten figures"
       " stay in their bunks marked little change. A banner reads twelve alike men, one diet, six cures, side by side."
       " The plate shows that because everything but the cure was held the same, the recovery of the citrus pair can"
       " be laid at the door of the fruit.")

CURES = ["cider", "vitriol", "vinegar", "sea water", "spice paste", "citrus"]


@figure("f4-02-opening-plate", size=(w(1.0), 3.4), aspect="equal", alt=ALT)
def opening_plate(c):
    # banner across the top
    c.rounded_rect(0.4, 9.2, 9.6, 9.9, 0.1, color="ink", width=1.0)
    c.text((5.0, 9.55), "twelve alike men, one diet, six cures, side by side", pos="center", size="footnotesize")

    # the deck: one roof over twelve bunks
    c.segment((0.6, 8.7), (9.4, 8.7), color="mutedtext", width=1.1)
    for k in range(12):
        x = 1.0 + k * 0.73
        person(c, x, 8.0, s=0.3, color="mutedtext", standing=False)
    c.text((5.0, 7.4), "one place, one diet, one stretch of time", pos="center", size="scriptsize", color="mutedtext")

    # six cups in a line, one per pair
    xs = [1.1 + k * 1.56 for k in range(6)]
    for x, name in zip(xs, CURES):
        if name == "citrus":
            cup(c, x, 5.4)
            fruit(c, x, 5.5)
            c.rounded_rect(x - 0.72, 4.7, x + 0.72, 6.3, 0.12, color="ink", width=1.2)
        else:
            cup(c, x, 5.4, color="mutedtext")
        c.text((x, 4.4), name, pos="center", size="scriptsize", color="mutedtext")

    # the result: the citrus pair recovers, the other ten stay ill
    cx = xs[5]
    c.path([(cx, 4.6), (cx, 3.2)], color="ink", width=1.1, arrow="->")
    person(c, cx - 0.35, 2.2, s=0.5)
    person(c, cx + 0.35, 2.2, s=0.5)
    c.text((cx, 1.3), "recovered", pos="center", size="footnotesize")

    c.text((3.0, 2.4), "the other ten:", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.0, 1.9), "little change", pos="center", size="footnotesize", color="mutedtext")
