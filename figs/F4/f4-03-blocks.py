"""F4, Chapter 3, fig:blocks. Blocking by shelf. Three shelves differ in warmth, a known nuisance; within each

shelf chance sends half the pots to the fed group and half to the control, so the warmth is held the same.
"""

from _f4_fair import frame, pot, say, spoon, w
from bhb.figlib import figure

ALT = ("A bench with three shelves, drawn as three stacked rows. The top shelf is marked warm, the middle shelf is"
       " marked middling, and the bottom shelf is marked cool, to show that the shelves differ in a known nuisance,"
       " the warmth. Each shelf holds four pots. Within each shelf, two pots carry a spoon to mark the fed treatment"
       " and two carry a crossed spoon to mark the control, and which two are fed is decided by chance within that"
       " shelf. A note reads each shelf gives both groups an equal share, so the warmth is held the same, and chance"
       " splits within each shelf. The picture shows that blocking balances a named nuisance across the groups while"
       " randomisation still guards the unseen differences.")

SIZE = (w(0.85), 3.3)
# for each shelf, the two of its four pots that chance gave the food
SHELVES = [("warm", 21.0, {0, 3}), ("middling", 13.2, {1, 2}), ("cool", 5.4, {0, 2})]


@figure("f4-03-blocks", size=SIZE, aspect="equal", alt=ALT)
def blocks(c):
    wide, _ = frame(c, *SIZE)
    mid = wide / 2
    spoon(c, 13.0, 30.2)
    say(c, 16.0, 30.2, "fed", pos="right")
    spoon(c, 26.0, 30.2, food=False)
    say(c, 29.0, 30.2, "control", pos="right")
    for name, y, fed in SHELVES:
        c.segment((7.8, y), (wide - 0.2, y), color="muted", width=1.3)
        say(c, 0.2, y + 2.2, name, pos="right")
        for k in range(4):
            x = 10.6 + 8.9 * k
            pot(c, x, y, h=3.2, half=1.6)
            spoon(c, x + 3.8, y + 2.8, food=k in fed)
    say(c, mid, 2.6, "each shelf gives both groups an equal share, so the warmth", "is held the same, and chance splits within each shelf")
