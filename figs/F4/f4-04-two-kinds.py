"""F4, Chapter 4, fig:two-kinds. The two kinds of repeat. On the left, three mice, each a fresh try, so three units.

On the right, three cells from one mouse, three looks at a single try, so still one unit. Only the left path adds
to the number your confidence rests on.
"""

from _f4_04 import CODE, MOUSE, mouse, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two paths down the page from one starting treatment. The left path is headed biological replicates. It"
       " branches to three separate mice, each drawn whole and each a slightly different size, with a label beneath"
       " reading three units, the spread is the spread of mice. The right path is headed technical replicates. It"
       " branches from one single mouse to three cells drawn inside that one mouse, with a label beneath reading one"
       " unit, three looks, the spread is the spread of cells in one mouse. A note at the bottom reads only the left"
       " path adds to n.")

LX, RX = 2.7, 7.3


@figure("f4-04-two-kinds", size=(w(0.85), 3.5), aspect="equal", alt=ALT)
def two_kinds(c):
    c.text((LX, 9.6), "biological replicates", pos="center", size="footnotesize")
    c.text((RX, 9.6), "technical replicates", pos="center", size="footnotesize")
    c.text((LX, 9.0), "a fresh unit each time", pos="center", size="scriptsize", color="mutedtext")
    c.text((RX, 9.0), "a fresh look each time", pos="center", size="scriptsize", color="mutedtext")

    # left: three separate mice, each a slightly different size
    for k, (y, s) in enumerate(zip((7.4, 5.3, 3.2), (0.95, 0.8, 1.05))):
        mouse(c, LX, y, s=s, color=MOUSE[k])
    c.text((LX, 1.7), "three units", pos="center", size="footnotesize")
    c.text((LX, 1.2), "the spread is of mice", pos="center", size="scriptsize", color="mutedtext")

    # right: one mouse, three cells inside it
    mouse(c, RX, 5.3, s=1.25, color=MOUSE[0])
    for dx, dy in ((-0.1, 0.0), (0.4, 0.25), (0.5, -0.25)):
        c.point((RX + dx, 5.3 + dy), r=2.2, color="ink")
    c.text((RX, 1.7), "one unit, three looks", pos="center", size="footnotesize")
    c.text((RX, 1.2), "the spread is of cells in one mouse", pos="center", size="scriptsize", color="mutedtext")

    c.text((5.0, 0.4), "only the left path adds to n", pos="center", size="footnotesize")
