"""F4, Chapter 5, fig:frame-and-draw. The simple random sample. You list the whole population, the frame, give each

member a number, and draw the numbers at random. Members four, seven and eleven come out this time; a second draw
would pick a different three.
"""

from _f4_05 import die, member, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A diagram in three columns. The left column is a numbered list headed the frame, with rows one to twelve,"
       " each a small figure standing for one member of the population. The middle column is headed draw at random"
       " and shows a die and three slips of paper bearing the numbers four, seven and eleven. The right column is"
       " headed the sample and shows the three members whose numbers were drawn, members four, seven and eleven,"
       " lifted out of the list. An arrow runs from the frame through the draw to the sample. A note below reads"
       " every member has the same known chance to be drawn.")

DRAWN = {4, 7, 11}


@figure("f4-05-frame-and-draw", size=(w(0.85), 3.3), aspect="equal", alt=ALT)
def frame_and_draw(c):
    # left column: the frame, a numbered list of twelve members in two columns of six
    c.text((1.9, 8.4), "the frame", pos="center", size="footnotesize")
    c.rounded_rect(0.3, 0.6, 3.5, 7.9, 0.12, color="muted", width=0.9)
    for i in range(12):
        col = i // 6
        row = i % 6
        x = 1.1 + col * 1.5
        y = 7.0 - row * 1.05
        c.text((x - 0.55, y + 0.1), f"{i + 1}", pos="center", size="scriptsize", color="mutedtext")
        member(c, x, y - 0.1, s=0.55, color=("accent" if (i + 1) in DRAWN else "ink"))

    # middle column: the random draw
    c.text((5.4, 8.4), "draw at random", pos="center", size="footnotesize")
    die(c, 5.4, 6.4, s=0.6)
    for k, n in enumerate(sorted(DRAWN)):
        y = 4.6 - k * 1.1
        c.rounded_rect(4.7, y - 0.35, 6.1, y + 0.35, 0.08, color="ink", width=0.9, fill=tint("accent", 0.85))
        c.text((5.4, y), f"{n}", pos="center", size="footnotesize")

    c.path([(3.6, 4.2), (4.6, 4.2)], color="muted", width=1.0, arrow="->")
    c.path([(6.2, 4.2), (7.2, 4.2)], color="muted", width=1.0, arrow="->")

    # right column: the sample
    c.text((8.6, 8.4), "the sample", pos="center", size="footnotesize")
    c.rounded_rect(7.3, 2.2, 9.9, 6.2, 0.12, color="muted", width=0.9)
    for k, n in enumerate(sorted(DRAWN)):
        x = 8.0 + (k % 2) * 1.2
        y = 5.2 - (k // 2) * 1.6
        c.text((x - 0.5, y + 0.1), f"{n}", pos="center", size="scriptsize", color="mutedtext")
        member(c, x, y - 0.1, s=0.6, color="accent")

    c.text((5.0, 1.3), "every member has the same known chance to be drawn", pos="center",
           size="scriptsize", color="mutedtext")
