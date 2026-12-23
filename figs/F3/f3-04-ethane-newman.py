"""F3, Chapter 4, fig:ethane-newman. Ethane looking straight down the carbon-carbon bond. On the left the staggered
shape, with the back bonds in the gaps between the front bonds; on the right the eclipsed shape, with the back bonds
hidden behind the front bonds. A turn of 60 degrees takes one to the other."""

import math

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure

R = 1.1          # radius of the back atom's circle
LF = 1.55        # length of a front bond, from the centre
LB = 1.15        # length of a back bond, from the rim


def ray(c, cx, cy, angle, r0, r1, color, width):
    a = math.radians(angle)
    c.segment((cx + r0 * math.cos(a), cy + r0 * math.sin(a)),
              (cx + r1 * math.cos(a), cy + r1 * math.sin(a)), color=color, width=width)


def newman(c, cx, front, back):
    cy = 0.0
    # the back atom is a circle with three bonds from its rim
    c.circle((cx, cy), R, color="muted", width=0.9)
    for ang in back:
        ray(c, cx, cy, ang, R, R + LB, "muted", 1.3)
    # the front atom is a dot with three bonds in a Y
    for ang in front:
        ray(c, cx, cy, ang, 0.0, LF, "ink", 1.5)
    c.point((cx, cy), color="ink", r=2.2)


@figure("f3-04-ethane-newman", size=(w(0.95), 2.4),
        alt="Two Newman projections of ethane side by side, looking straight down the carbon-carbon bond. The front"
            " carbon is a dot with three bonds in a Y. The back carbon is a circle with three bonds from its rim. On"
            " the left, the staggered shape: the three back bonds sit in the gaps between the three front bonds, 60"
            " degrees offset, labelled staggered, low energy. On the right, the eclipsed shape: the three back bonds"
            " sit almost directly behind the front bonds, labelled eclipsed, high energy. An arrow between them"
            " reads turn 60 degrees, and a note gives the gap as about 12 kilojoules per mole.")
def ethane_newman(c):
    front = [90, 210, 330]
    newman(c, -3.6, front, [30, 150, 270])            # staggered: back in the gaps
    newman(c, 3.6, front, [90 + 13, 210 + 13, 330 + 13])   # eclipsed: back just behind the front

    c.text((-3.6, -2.5), "staggered: low energy", pos="center", color="ink")
    c.text((3.6, -2.5), "eclipsed: high energy", pos="center", color="ink")
    c.arrow((-1.1, 1.6), (1.1, 1.6), color="accent", width=1.0, both=True)
    c.text((0.0, 2.1), "turn 60°", pos="center", size="footnotesize", color="accent")
    c.text((0.0, -3.4), "the gap is about 12 kJ/mol", pos="center", size="footnotesize", color="mutedtext")
