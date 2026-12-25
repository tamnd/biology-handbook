"""F4, Chapter 1, fig:opening-plate. Two ways to ask whether a plant food works. The left panel is a fair test, two

trays of seedlings alike in all but the food. The right panel is a tangled test, where the fed tray also sits in
bright light and the unfed tray in a dark corner, so food and light change together.
"""

from _f4_01 import CODE, ruler, spoon, tray, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels side by side, each showing two trays of seedlings and a question about plant food. The left panel"
       " is headed a fair test. Its two trays stand on the same windowsill in the same light, each with the same"
       " soil and the same water, and one tray gets a spoon of plant food while the other gets none. The only"
       " difference between the two trays is the plant food, so the difference in height at the end can be laid at"
       " the door of the food. The right panel is headed a tangled test. Here the tray with plant food also sits in"
       " bright light on the sill, and the tray without food sits in a dark corner. The two trays differ in two"
       " things at once, food and light, so a difference in height could come from either, and the test cannot tell"
       " them apart. A measuring ruler stands beside each panel to read the final height of the seedlings.")


def sun(c, cx, cy, r=0.5):
    c.circle((cx, cy), r, width=1.0)
    for a in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
        c.segment((cx + r * 1.3 * dx, cy + r * 1.3 * dy), (cx + r * 1.9 * dx, cy + r * 1.9 * dy), width=0.8)


@figure("f4-01-opening-plate", size=(w(1.0), 3.0), panels=2, cols=2, aspect="equal", alt=ALT)
def opening_plate(left, right):
    for c in (left, right):
        c.segment((0.4, 2.3), (9.6, 2.3), color="mutedtext", width=1.0)   # the windowsill
        tray(c, 3.0, 3.0, n=3, h=1.2)
        tray(c, 6.6, 3.0, n=3, h=1.2)
        ruler(c, 8.9, 5.2)
        c.text((8.9, 5.9), "height", pos="above", size="scriptsize", color="mutedtext")

    # the fair test: same light for both, only the food differs
    left.text((5.0, 8.4), "same light", pos="center", size="footnotesize", color="mutedtext")
    spoon(left, 3.0, 5.4, crossed=False)
    left.text((3.0, 6.0), "food", pos="above", size="footnotesize")
    spoon(left, 6.6, 5.4, crossed=True)
    left.text((6.6, 6.0), "no food", pos="above", size="footnotesize")
    left.text((5.0, 1.2), "one thing differs: the food", pos="center", size="footnotesize")
    left.caption = "a fair test"

    # the tangled test: the fed tray is also the bright tray
    sun(right, 3.0, 8.0)
    right.text((3.0, 6.9), "bright light", pos="center", size="footnotesize", color="mutedtext")
    right.rounded_rect(5.5, 6.4, 7.7, 8.6, 0.1, color="mutedtext", width=0.9, fill="white")
    right.text((6.6, 6.9), "dark corner", pos="center", size="footnotesize", color="mutedtext")
    spoon(right, 3.0, 5.4, crossed=False)
    right.text((3.0, 6.0), "food", pos="above", size="footnotesize")
    spoon(right, 6.6, 5.4, crossed=True)
    right.text((6.6, 6.0), "no food", pos="above", size="footnotesize")
    right.text((5.0, 1.2), "food and light both differ", pos="center", size="footnotesize")
    right.caption = "a tangled test"
