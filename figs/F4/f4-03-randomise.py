"""F4, Chapter 3, fig:randomise. A clean way to make two equal groups by chance: give each unit a random number,

sort the units by it, then cut the sorted list in half.
"""

from _f4_03 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Three columns show how a random number list turns an ordered row of units into a shuffled plan. The left"
       " column lists twelve seedlings in order, labelled one to twelve, each paired with a random number drawn"
       " beside it. The middle column shows the same twelve seedlings sorted by their random number, so their order"
       " is now mixed. The right column shows the sorted list cut in half, with the top six sent to the fed group"
       " and the bottom six sent to the control group, and the fed and unfed units now sitting in no pattern. An"
       " arrow runs from left to right across the three columns, labelled give each unit a random number, sort by"
       " it, then cut in half.")

# unit label and its random number, then the sorted order
UNITS = [(1, 0.72), (2, 0.14), (3, 0.58), (4, 0.91), (5, 0.33), (6, 0.06),
         (7, 0.80), (8, 0.47), (9, 0.21), (10, 0.65), (11, 0.39), (12, 0.88)]


def chip(c, x, y, label, fill=None):
    c.rounded_rect(x - 0.5, y - 0.22, x + 0.5, y + 0.22, 0.06, color="ink", width=0.9, fill=fill)
    c.text((x, y), label, pos="center", size="scriptsize")


@figure("f4-03-randomise", size=(w(0.85), 3.4), aspect="equal", alt=ALT)
def randomise(c):
    top = 8.6
    dy = 0.68
    # left column: units in order, with a random number beside each
    c.text((1.1, top + 0.7), "in order", pos="center", size="scriptsize", color="mutedtext")
    for i, (u, r) in enumerate(UNITS):
        y = top - i * dy
        chip(c, 0.8, y, str(u))
        c.text((1.9, y), f"{r:.2f}", pos="center", size="scriptsize", color="mutedtext")
    # middle column: sorted by the random number
    srt = sorted(UNITS, key=lambda t: t[1])
    c.text((5.0, top + 0.7), "sorted by it", pos="center", size="scriptsize", color="mutedtext")
    for i, (u, r) in enumerate(srt):
        y = top - i * dy
        chip(c, 5.0, y, str(u))
    # right column: cut in half
    c.text((9.0, top + 0.7), "cut in half", pos="center", size="scriptsize", color="mutedtext")
    for i, (u, r) in enumerate(srt):
        y = top - i * dy
        fed = i < 6
        chip(c, 9.0, y, str(u), fill=tint("accent", 0.85) if fed else tint("ink", 0.92))
    c.text((9.0, top - 6 * dy + 0.34), "fed", pos="center", size="scriptsize", color="accent")
    c.text((9.0, top - 6 * dy - 0.02), "control", pos="center", size="scriptsize", color="mutedtext")
    c.segment((9.8, top - 5.5 * dy), (9.8, top - 2.5 * dy), color="accent", width=1.1)
    c.segment((9.8, top - 11.5 * dy), (9.8, top - 6.5 * dy), color="mutedtext", width=1.1)
    # arrows between the columns
    c.path([(2.6, top - 5.5 * dy), (4.2, top - 5.5 * dy)], color="muted", width=1.0, arrow="->")
    c.path([(5.9, top - 5.5 * dy), (8.1, top - 5.5 * dy)], color="muted", width=1.0, arrow="->")
    c.text((5.0, top - 12 * dy + 0.1), "give each unit a random number, sort by it, then cut in half",
           pos="center", size="scriptsize")
