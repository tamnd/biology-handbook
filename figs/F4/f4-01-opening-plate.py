"""F4, Chapter 1, fig:opening-plate. Two ways to ask whether a plant food works. The left panel is a fair test, two

trays of seedlings alike in all but the food. The right panel is a tangled test, where the fed tray also sits in
bright light and the unfed tray in a dark corner, so food and light change together.
"""

from _f4_fair import panel_frame, ruler, say, spoon, sun, tray, w
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

ALT = ("Two panels side by side, each showing two trays of seedlings and a question about plant food. The left panel"
       " is headed a fair test. Its two trays stand on the same windowsill in the same light, each with the same soil"
       " and the same water, and one tray gets a spoon of plant food while the other gets none. The only difference"
       " between the two trays is the plant food, so the difference in height at the end can be laid at the door of"
       " the food. The right panel is headed a tangled test. Here the tray with plant food also sits in bright light"
       " on the sill, and the tray without food sits in a dark corner. The two trays differ in two things at once,"
       " food and light, so a difference in height could come from either, and the test cannot tell them apart. A"
       " measuring ruler stands beside each panel to read the final height of the seedlings.")

SIZE = (w(1.0), 3.1)
FED, UNFED = 4.9, 14.4                 # the middle of each tray


@figure("f4-01-opening-plate", size=SIZE, panels=2, cols=2, aspect="equal", alt=ALT)
def opening_plate(left, right):
    for c in (left, right):
        wide, _ = panel_frame(c, *SIZE)
        c.segment((0.6, 4.6), (wide - 0.4, 4.6), color="muted", width=1.2)          # the windowsill
        for x, fed, words in ((FED, True, "food"), (UNFED, False, "no food")):
            tray(c, x, 4.6, [4.2, 4.2, 4.2], half=3.4)
            spoon(c, x - 0.4, 13.6, food=fed)
            say(c, x, 16.2, words)
        ruler(c, 21.0, 4.6, 13.6)
        say(c, 21.6, 15.2, "height", color="muted")

    # the fair test: one sun for both trays, and the food is the one thing that differs
    sun(left, 5.2, 22.6)
    say(left, 8.4, 22.6, "same light", pos="right")
    say(left, 12.1, 2.0, "one thing differs: the food")
    left.caption = "a fair test"

    # the tangled test: the fed tray is also the bright tray
    sun(right, FED, 24.0)
    say(right, FED, 20.2, "bright light")
    right.path([(10.6, 4.6), (18.2, 4.6), (18.2, 26.6), (10.6, 26.6)], color=None, fill=tint("ink", 0.82), closed=True,
               layer=FILL)
    say(right, UNFED, 24.0, "dark corner")
    say(right, 12.1, 2.0, "food and light both differ")
    right.caption = "a tangled test"
