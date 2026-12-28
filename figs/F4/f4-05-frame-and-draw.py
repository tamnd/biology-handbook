"""F4, Chapter 5, fig:frame-and-draw. The simple random sample. You list the whole population, the frame, give each

member a number, and draw the numbers at random. Members four, seven and eleven come out this time; a second draw
would pick a different three.
"""

from _f4_05 import die, member, w
from bhb.figlib import figure, tint

DRAWN = (4, 7, 11)


def numbered(c, x, y, n, color):
    """The number of a member with its small figure to the right, both centred on the height y."""
    c.text((x, y), f"{n}", color="mutedtext")
    member(c, x + 0.45, y - 0.18, s=0.65, color=color)

ALT = ("A diagram in three columns, each in a box. The left column is a numbered list headed the frame, with the"
       " numbers one to twelve in two columns, each beside a small figure standing for one member of the population."
       " The middle column is headed draw at random and shows a die and three slips of paper bearing the numbers"
       " four, seven and eleven. The right column is headed the sample and shows the three members whose numbers were"
       " drawn, members four, seven and eleven, which are also marked in colour in the list. An arrow runs from the"
       " frame to the draw and another from the draw to the sample. A note below reads every member has the same"
       " known chance to be drawn.")


@figure("f4-05-frame-and-draw", size=(w(0.85), 3.3), aspect="equal", alt=ALT)
def frame_and_draw(c):
    for x0, x1, head in ((0.05, 3.05, "the frame"), (4.05, 5.85, "draw at random"), (6.85, 8.75, "the sample")):
        c.text(((x0 + x1) / 2, 6.0), "\\strut " + head)
        c.rounded_rect(x0, 1.25, x1, 5.65, 0.1, color="muted", width=0.9)
    for x in (3.15, 5.95):
        c.segment((x, 3.45), (x + 0.8, 3.45), color="muted", width=1.0, arrow="->")

    # the frame, a numbered list of twelve members in two columns of six
    for i in range(12):
        numbered(c, 0.65 + 1.4 * (i // 6), 5.2 - 0.7 * (i % 6), i + 1, "accent" if i + 1 in DRAWN else "ink")

    # the random draw, and the members whose numbers came out
    die(c, 4.95, 4.95, s=0.33)
    for k, n in enumerate(DRAWN):
        y = 3.95 - 0.9 * k
        c.rounded_rect(4.5, y - 0.27, 5.4, y + 0.27, 0.05, width=0.9, fill=tint("accent", 0.85))
        c.text((4.95, y), f"{n}")
        numbered(c, 7.6, y, n, "accent")

    c.text((4.4, 0.6), "every member has the same known chance to be drawn", color="mutedtext")
