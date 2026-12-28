"""F3, Chapter 5, fig:f3-05-hands-mirror. A left hand and a right hand on the two sides of a mirror."""

from _f3_05 import hand, mirror
from _f3_kit import CODE, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-hands-mirror", size=(4.49, 2.4),
        alt="A left hand and a right hand drawn as rounded shapes, one on each side of a vertical dashed line"
            " marked mirror. Each hand has a palm, four fingers and a thumb. The right hand is the mirror image of"
            " the left: the thumbs point toward each other. A note says no turn in the page lays one hand on the"
            " other.")
def hands_mirror(c):
    inch(c)
    for x, side, name in ((0.95, 1, "left hand"), (3.35, -1, "right hand")):
        hand(c, (x, 0.1), 1.05, side)
        c.text((x, -0.72), name, pos="below")
    mirror(c, 2.15, -0.75, 0.8)
    c.text((2.15, -1.1), "no turn in the page lays one on the other", pos="center", color="muted")
