"""F4, Chapter 3, fig:summary. The chapter on one picture: chance splits one pool into two groups, blocks hold a

named nuisance the same, and the reading at the end is blind.
"""

from _f4_03 import CODE, coin, eye, smallpot, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of chance as a tool. At the top, one pool of alike units passes through a chance device,"
       " drawn as a coin, which splits it into a treatment group and a control group with no pattern. A label reads"
       " chance splits, so unseen differences spread evenly. To the left, a stack of blocks shows alike units"
       " grouped before the split, with the note block a named nuisance, then randomise within each block. At the"
       " bottom, a measurer reads a unit marked with a code number, with the note blind the reading, so a hope"
       " cannot colour it. A banner across the top reads chance for what you cannot name, blocks for what you can,"
       " blinding for the reading.")


@figure("f4-03-summary", size=(w(0.7), 3.6), aspect="equal", alt=ALT)
def summary(c):
    c.text((5.0, 9.7), "chance for what you cannot name, blocks for what you can, blinding for the reading",
           pos="center", size="scriptsize")
    # pool to coin to two groups
    c.rounded_rect(3.7, 8.0, 6.3, 8.7, 0.12, color="ink", width=1.0, fill=tint("ink", 0.95))
    c.text((5.0, 8.35), "one pool", pos="center", size="scriptsize", color="mutedtext")
    coin(c, 5.0, 7.0, r=0.4, face="")
    c.path([(5.0, 7.9), (5.0, 7.4)], color="muted", width=1.0, arrow="->")
    c.path([(4.6, 6.6), (3.3, 5.9)], color="muted", width=1.0, arrow="->")
    c.path([(5.4, 6.6), (6.7, 5.9)], color="muted", width=1.0, arrow="->")
    smallpot(c, 3.3, 5.2)
    smallpot(c, 6.7, 5.2)
    c.text((3.3, 4.4), "treatment", pos="center", size="scriptsize", color="accent")
    c.text((6.7, 4.4), "control", pos="center", size="scriptsize", color="mutedtext")
    c.text((5.0, 6.35), "chance splits, so unseen differences spread evenly",
           pos="center", size="scriptsize", color="mutedtext")
    # the block stack to the left
    for k in range(3):
        c.rounded_rect(0.4, 5.0 + 0.5 * k, 1.9, 5.4 + 0.5 * k, 0.05, color="muted", width=0.8,
                       fill=tint("ink", 0.93))
    c.text((1.15, 4.3), "block a named", pos="center", size="scriptsize", color="mutedtext")
    c.text((1.15, 3.9), "nuisance, then", pos="center", size="scriptsize", color="mutedtext")
    c.text((1.15, 3.5), "randomise within", pos="center", size="scriptsize", color="mutedtext")
    # the blind reading at the bottom
    eye(c, 3.3, 2.2, r=0.26, barred=True)
    smallpot(c, 5.4, 1.9)
    c.rounded_rect(5.0, 1.3, 5.8, 1.7, 0.05, color="ink", width=0.9)
    c.text((5.4, 1.5), "7", pos="center", size="scriptsize")
    c.text((5.0, 0.7), "blind the reading, so a hope cannot colour it",
           pos="center", size="scriptsize", color="mutedtext")
