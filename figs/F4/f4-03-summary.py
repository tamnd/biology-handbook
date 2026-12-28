"""F4, Chapter 3, fig:summary. The chapter on one picture: chance splits one pool into two groups, blocks hold a

named nuisance the same, and the reading at the end is blind.
"""

from _f4_fair import box, coin, fork, frame, person, pot, say, seedling, w
from bhb.figlib import figure

ALT = ("A single picture of chance as a tool. At the top, one pool of alike units passes through a chance device,"
       " drawn as a coin, which splits it into a treatment group and a control group with no pattern. A label reads"
       " chance splits, so unseen differences spread evenly. To the left, a stack of blocks shows alike units grouped"
       " before the split, with the note block a named nuisance, then randomise within each block. At the bottom, a"
       " measurer reads a unit marked with a code number, with the note blind the reading, so a hope cannot colour"
       " it. A banner across the top reads chance for what you cannot name, blocks for what you can, blinding for the"
       " reading.")

SIZE = (w(0.95), 3.6)
COIN = 25.0


@figure("f4-03-summary", size=SIZE, aspect="equal", alt=ALT)
def summary(c):
    wide, high = frame(c, *SIZE)
    box(c, 0.1, high - 4.5, wide - 0.1, high - 0.1)
    say(c, wide / 2, high - 1.5, "chance for what you cannot name, blocks for what you can,", "blinding for the reading")

    # chance splits the pool
    box(c, COIN - 5.0, 26.0, COIN + 5.0, 28.8)
    say(c, COIN, 27.4, "one pool")
    c.segment((COIN, 25.8), (COIN, 24.4), width=1.0, arrow="->")
    coin(c, COIN, 22.4, r=1.8, face="H")
    fork(c, COIN, 20.4, COIN - 5.6, COIN + 5.6, 17.4)
    for x, group in ((COIN - 5.6, "treatment"), (COIN + 5.6, "control")):
        box(c, x - 4.8, 14.2, x + 4.8, 17.0)
        say(c, x, 15.6, group)
    say(c, 32.6, 24.6, "chance splits, so", "unseen differences", "spread evenly", pos="right")

    # the blocks, made before the split
    for k in range(3):
        y = 22.6 + 2.2 * k
        c.rounded_rect(1.0, y, 10.6, y + 1.9, 0.3, width=0.9, fill="white")
        for i in range(4):
            seedling(c, 2.6 + 2.13 * i, y + 0.15, 1.5, reach=0.7)
    c.segment((11.2, 22.9), (COIN - 2.4, 22.4), color="muted", width=1.0, arrow="->")
    say(c, 0.4, 20.4, "block a named", "nuisance, then", "randomise within", "each block", pos="right")

    # the blind reading
    c.segment((0.4, 12.4), (wide - 0.4, 12.4), color="light", width=0.8)
    c.segment((6.0, 0.8), (27.6, 0.8), color="muted", width=0.9)
    person(c, 10.0, 0.8, h=8.0)
    c.segment((11.8, 7.6), (22.8, 6.8), color="muted", width=0.9, dash="dashed", arrow="->")
    pot(c, COIN, 0.8, h=4.6, half=2.2, deep=2.8, tag="7", color="accent")
    say(c, 32.6, 7.2, "blind the reading,", "so a hope", "cannot colour it", pos="right")
