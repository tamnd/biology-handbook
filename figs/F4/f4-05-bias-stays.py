"""F4, Chapter 5, fig:bias-stays. Two kinds of error on a target, where the centre is the truth. A fair method

scatters around the centre, and a larger sample draws the scatter onto the centre. A biased method scatters around a
point off to one side, and a larger sample draws the scatter onto that wrong point, not the centre.
"""

from _f4_05 import target, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four targets in two columns and two rows. Each target is a set of rings with a cross at the centre marking"
       " the truth. The left column is headed fair method and the right column is headed biased method. The top row"
       " is headed small sample and the bottom row is headed large sample. Top left, fair and small, a loose scatter"
       " of shots spread around the centre cross. Bottom left, fair and large, a tight cluster of shots on the"
       " centre cross. Top right, biased and small, a loose scatter of shots spread around a point well to the right"
       " of the centre. Bottom right, biased and large, a tight cluster of shots around that same wrong point to the"
       " right, far from the centre. A note reads size pulls the shots together, it does not move them to the"
       " centre.")

LOOSE = [(-0.45, 0.3), (0.35, -0.2), (0.1, 0.5), (-0.3, -0.45), (0.5, 0.15), (-0.05, 0.0), (0.25, 0.35)]
TIGHT = [(-0.14, 0.1), (0.1, -0.08), (0.05, 0.16), (-0.1, -0.12), (0.13, 0.03), (0.0, 0.0), (0.08, 0.1)]
BIAS = 0.7


def shift(shots, dx):
    return [(sx + dx, sy) for (sx, sy) in shots]


@figure("f4-05-bias-stays", size=(w(0.85), 3.5), aspect="equal", alt=ALT)
def bias_stays(c):
    R = 1.25
    LX, RX = 3.0, 7.4
    TY, BY = 6.4, 2.2

    c.text((LX, 8.3), "fair method", pos="center", size="footnotesize")
    c.text((RX, 8.3), "biased method", pos="center", size="footnotesize")
    c.text((0.3, TY), "small", pos="right", size="scriptsize", color="mutedtext")
    c.text((0.3, BY), "large", pos="right", size="scriptsize", color="mutedtext")

    target(c, LX, TY, R, shots=LOOSE)
    target(c, LX, BY, R, shots=TIGHT)
    target(c, RX, TY, R, shots=shift(LOOSE, BIAS))
    target(c, RX, BY, R, shots=shift(TIGHT, BIAS))

    c.text((5.0, 0.3), "size pulls the shots together, it does not move them to the centre",
           pos="center", size="scriptsize", color="mutedtext")
