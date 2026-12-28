"""F4, Chapter 4, fig:two-kinds. The two kinds of repeat. On the left, three mice, each a fresh try, so three units.

On the right, three cells from one mouse, three looks at a single try, so still one unit. Only the left path adds
to the number your confidence rests on.
"""

from _f4_04 import MOUSE, mouse, w
from bhb.figlib import figure

LX, RX = 2.2, 6.8          # the middle of each path

ALT = ("Two paths down the page, each starting from a treatment. The left path is headed biological replicates, a"
       " fresh unit each time. Three arrows run from the treatment to three separate mice, each in its own colour and"
       " each a slightly different size, with a label beneath reading three units, the spread is of mice. The right"
       " path is headed technical replicates, a fresh look each time. One arrow runs from the treatment to one large"
       " mouse with three cells drawn inside it, with a label beneath reading one unit, three looks, the spread is of"
       " cells in one mouse. A note at the bottom reads only the left path adds to n.")


@figure("f4-04-two-kinds", size=(w(0.85), 3.2), aspect="equal", alt=ALT)
def two_kinds(c):
    for x, kind, fresh in ((LX, "biological replicates", "a fresh unit each time"),
                           (RX, "technical replicates", "a fresh look each time")):
        c.text((x, 6.2), "\\strut " + kind)
        c.text((x, 5.87), "\\strut " + fresh, color="mutedtext")
        c.text((x, 5.2), "\\strut treatment")

    # left: three separate mice, each a slightly different size, each with its own treatment
    for k, (dx, s) in enumerate(((-1.45, 0.38), (0.0, 0.34), (1.45, 0.42))):
        c.segment((LX + 0.25 * dx, 4.97), (LX + 0.95 * dx, 4.2), width=0.9, arrow="->")
        mouse(c, LX + dx + 0.12, 3.8, s=s, color=MOUSE[k])
    c.text((LX, 2.55), "\\strut three units")
    c.text((LX, 2.22), "\\strut the spread is of mice", color="mutedtext")

    # right: one mouse, three cells inside it
    c.segment((RX, 4.97), (RX, 4.42), width=0.9, arrow="->")
    mouse(c, RX + 0.1, 3.8, s=0.92, color=MOUSE[0])
    for dx, dy in ((-0.5, -0.1), (-0.02, 0.14), (0.42, -0.12)):
        c.circle((RX + dx, 3.8 + dy), 0.12, width=0.9)
        c.point((RX + dx, 3.8 + dy), r=1.1)
    c.text((RX, 2.55), "\\strut one unit, three looks")
    c.text((RX, 2.22), "\\strut the spread is of cells", color="mutedtext")
    c.text((RX, 1.89), "\\strut in one mouse", color="mutedtext")

    c.segment((0.1, 1.5), (8.9, 1.5), color="muted", width=0.8)
    c.text((4.5, 1.1), "only the left path adds to n")
