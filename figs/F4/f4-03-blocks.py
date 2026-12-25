"""F4, Chapter 3, fig:blocks. Blocking by shelf. Three shelves differ in warmth, a known nuisance; within each

shelf chance sends half the pots to the fed group and half to the control, so the warmth is held the same.
"""

from _f4_03 import CODE, mark, smallpot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A bench with three shelves, drawn as three stacked rows. The top shelf is marked warm, the middle shelf is"
       " marked middling, and the bottom shelf is marked cool, to show that the shelves differ in a known nuisance,"
       " the warmth. Each shelf holds four pots. Within each shelf, two pots carry a spoon to mark the fed treatment"
       " and two carry a crossed spoon to mark the control, and which two are fed is decided by chance within that"
       " shelf. A note reads each shelf gives both groups an equal share, so the warmth is held the same, and chance"
       " splits within each shelf. The picture shows that blocking balances a named nuisance across the groups while"
       " randomisation still guards the unseen differences.")

# per shelf, which two of the four pots are fed, chosen by chance within the shelf
SHELVES = [("warm", 7.0, {0, 3}), ("middling", 4.4, {1, 2}), ("cool", 1.8, {0, 2})]


@figure("f4-03-blocks", size=(w(0.85), 3.2), aspect="equal", alt=ALT)
def blocks(c):
    xs = [2.2, 4.0, 5.8, 7.6]
    for name, cy, fed in SHELVES:
        c.segment((1.4, cy - 0.5), (8.6, cy - 0.5), color="mutedtext", width=1.1)   # the shelf
        c.text((0.9, cy + 0.1), name, pos="left", size="scriptsize", color="mutedtext")
        for col, x in enumerate(xs):
            smallpot(c, x, cy)
            mark(c, x + 0.5, cy + 0.2, crossed=(col not in fed))
    c.text((5.0, 9.0), "each shelf gives both groups an equal share,", pos="center", size="scriptsize")
    c.text((5.0, 8.55), "so the warmth is held the same, and chance splits within each shelf",
           pos="center", size="scriptsize", color="mutedtext")
