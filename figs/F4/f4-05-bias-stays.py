"""F4, Chapter 5, fig:bias-stays. Two kinds of error on a target, where the centre is the truth. A fair method

scatters around the centre, and a larger sample draws the scatter onto the centre. A biased method scatters around a
point off to one side, and a larger sample draws the scatter onto that wrong point, not the centre.
"""

from _f4_05 import target, w
from bhb.figlib import figure

# twelve shots with their mean on (0, 0), in radii of the target. A larger sample pulls each one in toward the mean.
SHOTS = [(-0.4, 0.14), (0.36, -0.2), (0.1, 0.4), (-0.24, -0.36), (0.4, 0.14), (-0.08, 0.02), (0.22, 0.26), (0.08, -0.4),
         (-0.26, 0.34), (-0.4, -0.12), (0.14, -0.12), (0.08, -0.1)]
BIAS = 0.52                # the biased method aims at this point, to the right of the truth
R = 1.12
LX, RX = 3.35, 6.9

ALT = ("Four targets in two columns and two rows, each with twelve shots. Each target is a set of rings with a cross"
       " at the centre marking the truth, and each shot is the estimate from one sample. The left column is headed"
       " fair method and the right column is headed biased method. The top row is marked small sample and the bottom"
       " row is marked large sample. Top left, fair and small, a loose scatter of shots spread around the centre"
       " cross. Bottom left, fair and large, a tight cluster of shots on the centre cross. Top right, biased and"
       " small, a loose scatter of shots spread around a point well to the right of the centre. Bottom right, biased"
       " and large, a tight cluster of shots around that same wrong point to the right, far from the centre. A note"
       " reads size pulls the shots together, it does not move them to the centre.")


@figure("f4-05-bias-stays", size=(w(0.85), 3.5), aspect="equal", alt=ALT)
def bias_stays(c):
    c.text((LX, 6.35), "\\strut fair method")
    c.text((RX, 6.35), "\\strut biased method")
    for y, words, k in ((4.9, "small sample", 1.0), (2.45, "large sample", 0.28)):
        c.text((0.05, y), words, pos="right", color="mutedtext")
        target(c, LX, y, R, shots=[(k * x, k * z) for x, z in SHOTS])
        target(c, RX, y, R, shots=[(k * x + BIAS, k * z) for x, z in SHOTS])
    c.text((4.45, 0.8), "\\strut each shot is the estimate from one sample", color="mutedtext")
    c.text((4.45, 0.45), "\\strut size pulls the shots together, it does not move them to the centre",
           color="mutedtext")
