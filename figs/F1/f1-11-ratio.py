"""F1, Chapter 11, fig:ratio. The ratio of bacteria to human cells, read off a dial. With the colon full the ratio

sits near 1.3. Soon after the toilet it drops near 0.9. The old ten to one claim, far off to the side, is now known
to be wrong. Values from Sender, Fuchs and Milo [senderfuchs2016].
"""

import math

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def _hand(c, cx, cy, r, frac, color, width):
    # frac runs 0 at left (angle 180) to 1 at right (angle 0)
    ang = math.radians(180 - 180 * frac)
    c.segment((cx, cy), (cx + r * math.cos(ang), cy + r * math.sin(ang)), color=color, width=width)


@figure("f1-11-ratio", size=(w(0.8), 2.4), aspect="auto",
        alt="A half-circle dial reading from zero on the left to ten on the right, with a mark at one in the"
            " middle. One needle points just past one and is labelled colon full, about 1.3. A fainter needle points"
            " just below one and is labelled soon after the toilet, about 0.9. A greyed mark far to the right at ten"
            " is labelled the old claim. The real ratio swings around one, nowhere near ten.")
def ratio(c):
    cx, cy, r = 32, 6, 22

    # dial arc and scale marks at 0, 1, 10 (positions chosen to read like a meter)
    c.arc((cx, cy), r, 0, 180, color="ink", width=1.2)
    marks = [(0.0, "0"), (0.5, "1"), (1.0, "10")]
    for frac, lab in marks:
        ang = math.radians(180 - 180 * frac)
        x0, y0 = cx + (r - 2) * math.cos(ang), cy + (r - 2) * math.sin(ang)
        x1, y1 = cx + r * math.cos(ang), cy + r * math.sin(ang)
        c.segment((x0, y0), (x1, y1), color="ink", width=1.0)
        xl, yl = cx + (r + 2.5) * math.cos(ang), cy + (r + 2.5) * math.sin(ang)
        c.text((xl, yl), lab, pos="center", size="footnotesize", color="mutedtext")

    # the two real needles sit just either side of the 1 mark (frac near 0.5)
    _hand(c, cx, cy, r - 4, 0.56, "ink", 2.6)       # colon full, about 1.3
    _hand(c, cx, cy, r - 6, 0.46, tint("ink", 0.55), 1.8)  # soon after the toilet, about 0.9
    c.circle((cx, cy), 1.1, color="ink", width=1.0, fill="ink")

    c.text((cx + 6, cy + r - 2), "colon full, about 1.3", pos="right", size="footnotesize")
    c.text((cx - 8, cy + r - 6), "soon after", pos="left", size="footnotesize", color="mutedtext")
    c.text((cx - 8, cy + r - 9.5), "the toilet, about 0.9", pos="left", size="footnotesize", color="mutedtext")
    c.text((cx + r + 3, cy - 1), "the old claim", pos="right", size="footnotesize", color="mutedtext")
