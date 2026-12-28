"""F4, Chapter 3, fig:randomise. A clean way to make two equal groups by chance: give each unit a random number,

sort the units by it, then cut the sorted list in half.
"""

from _f4_fair import frame, say, w
from bhb.figlib import figure, tint

ALT = ("Three columns show how a random number list turns an ordered row of units into a shuffled plan. The left"
       " column lists twelve seedlings in order, labelled one to twelve, each paired with a random number drawn"
       " beside it. The middle column shows the same twelve seedlings sorted by their random number, so their order"
       " is now mixed. The right column shows the sorted list cut in half, with the top six sent to the fed group and"
       " the bottom six sent to the control group, and the fed and unfed units now sitting in no pattern. An arrow"
       " runs from left to right across the three columns, labelled give each unit a random number, sort by it, then"
       " cut in half.")

SIZE = (w(0.85), 3.5)
# each unit with its random number
UNITS = [(1, 0.72), (2, 0.14), (3, 0.58), (4, 0.91), (5, 0.33), (6, 0.06),
         (7, 0.80), (8, 0.47), (9, 0.21), (10, 0.65), (11, 0.39), (12, 0.88)]
FIRST, PITCH = 25.2, 2.2
LISTED, SORTED, CUT = 3.6, 17.6, 31.6  # the middle of the unit labels in each column


def chip(c, x, y, unit, fill="white"):
    c.rounded_rect(x - 1.5, y - 0.9, x + 1.5, y + 0.9, 0.3, width=0.8, fill=fill)
    say(c, x, y, str(unit))


@figure("f4-03-randomise", size=SIZE, aspect="equal", alt=ALT)
def randomise(c):
    wide, _ = frame(c, *SIZE)
    say(c, wide / 2, 32.7, "give each unit a random number, sort by it, then cut in half")
    c.segment((1.0, 30.8), (wide - 1.0, 30.8), color="muted", width=1.1, arrow="->")
    order = sorted(UNITS, key=lambda unit: unit[1])
    for x, words, units in ((LISTED, "in order", UNITS), (SORTED, "sorted by it", order)):
        say(c, x + 1.8, 28.2, words, color="muted")
        for k, (unit, number) in enumerate(units):
            y = FIRST - PITCH * k
            chip(c, x, y, unit)
            say(c, x + 2.6, y, f"{number:.2f}", pos="right", color="muted")
    say(c, CUT + 1.8, 28.2, "cut in half", color="muted")
    for k, (unit, _) in enumerate(order):
        chip(c, CUT, FIRST - PITCH * k, unit, fill=tint("accent", 0.8) if k < 6 else "white")
    for name, first, last, color in (("fed", 0, 5, "accent"), ("control", 6, 11, "muted")):
        top, low = FIRST - PITCH * first + 0.9, FIRST - PITCH * last - 0.9
        c.segment((CUT + 2.6, low), (CUT + 2.6, top), color=color, width=1.4)
        say(c, CUT + 3.8, (top + low) / 2, name, pos="right", color=color)
    cut = FIRST - 5.5 * PITCH
    c.segment((CUT - 3.4, cut), (wide - 0.6, cut), width=0.9, dash="dashed")
    for x in (LISTED, SORTED):
        c.segment((x + 7.0, cut), (x + 10.2, cut), color="muted", width=1.1, arrow="->")
