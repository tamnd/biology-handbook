"""F1, Chapter 11, fig:ratio. The ratio of bacteria to human cells, read off a dial. With the colon full the ratio
sits near 1.3. Soon after the toilet it drops near 0.9. The old ten to one claim, far off to the side, is now known
to be wrong. Values from Sender, Fuchs and Milo [senderfuchs2016].
"""

import math

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


X, Y, R = 1.95, 0.5, 0.95          # inches, the middle and the radius of the dial


def at(ratio, r):
    """The point of the dial for a ratio between 0, on the left, and 2, on the right, at the distance r."""
    a = math.radians(180 - 90 * ratio)
    return (X + r * math.cos(a), Y + r * math.sin(a))


@figure("f1-11-ratio", size=(w(0.8), 2.1), aspect="equal",
        alt="A dial with a needle, marked from zero on the left through one in the centre to two on the right,"
            " with a far mark at ten, off the dial, greyed out and labelled the old claim. The needle sits a"
            " little past one, labelled colon full, about 1.3. A faint second needle sits a little below one,"
            " labelled soon after the toilet, about 0.9. A note under the dial reads the ratio swings around"
            " one. The picture shows that the ratio of bacteria to human cells stays close to one and moves"
            " about it, nowhere near the old mark of ten.")
def ratio(c):
    # the unit of the canvas is one inch
    c.arc((X, Y), R, 0, 180, color="ink", width=1.2)
    for value in (0, 0.5, 1, 1.5, 2):
        c.segment(at(value, R - (0.1 if value == int(value) else 0.06)), at(value, R), color="ink", width=1.0)
    for value in (0, 1, 2):
        c.text(at(value, R - 0.18), str(value), pos="center", size="footnotesize", color="mutedtext")
    c.segment((X, Y), at(0.9, R + 0.1), color=tint("ink", 0.55), width=1.6)         # soon after the toilet
    c.segment((X, Y), at(1.3, R + 0.1), color="ink", width=2.4)                     # the colon full
    c.circle((X, Y), 0.05, color="ink", width=1.0, fill="ink")
    c.text((2.5, 1.64), "\\strut colon full,", pos="right", size="footnotesize", gap=0)
    c.text((2.5, 1.46), "\\strut about 1.3", pos="right", size="footnotesize", gap=0)
    c.text((1.72, 1.84), "\\strut soon after the toilet,", pos="left", size="footnotesize", color="mutedtext", gap=0)
    c.text((1.72, 1.66), "\\strut about 0.9", pos="left", size="footnotesize", color="mutedtext", gap=0)
    # the old claim, far off the dial
    c.segment((X + R + 0.08, Y), (3.72, Y), color=tint("ink", 0.55), width=0.9, dash="dotted")
    c.segment((3.72, Y - 0.07), (3.72, Y + 0.07), color=tint("ink", 0.55), width=1.2)
    c.text((3.72, Y + 0.18), "10", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.72, Y - 0.17), "\\strut the old claim", pos="center", size="footnotesize", color="mutedtext")
    c.text((1.95, 0.14), "\\strut the ratio swings around one", pos="center", size="footnotesize")
