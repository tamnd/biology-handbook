"""C1, Chapter 12, fig:switching-off. The cyclic AMP relay drawn once more, with its four off-switches marked by small
scissors. 1, the signal molecule leaves the receptor. 2, the G protein cuts its own GTP and rejoins. 3, a
phosphodiesterase cuts the ring of cyclic AMP into a straight, dead form. 4, a phosphatase pulls the phosphate tags off
the target proteins. Every on-switch has a matching off-switch, so the signal can end. A drawing of our own, not to
scale."""

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import (ENERGY, ENZYME, MESSENGER, RECEPTOR, SIGNAL, bilayer,
                    gprotein, scissors, seven_helix)

CODE = "C1"


@figure("c1-12-switching-off", size=(4.77, 2.8),
        alt="Four off-switches of the cyclic AMP relay, numbered 1 to 4, each marked by small scissors. One, at a "
            "receptor in a short patch of skin on the left, the rust-red signal molecule leaves, drawn with an upward "
            "arrow. Two, just inside, the green G protein has cut its GTP back to GDP and rejoined. Three, in the "
            "middle, a phosphodiesterase cuts a teal ring of cyclic AMP into a straight, dead form. Four, on the "
            "right, a phosphatase pulls a phosphate tag off a target protein.")
def switching_off(c):
    # a short patch of skin over the receptor only, on the left
    bilayer(c, -4.4, -2.0, 3.0, h=0.9)
    c.text((-4.6, 3.7), "outside", pos="left", color="muted")
    c.text((-4.6, 2.3), "inside", pos="left", color="muted")

    # 1. the signal molecule leaves the receptor
    seven_helix(c, -3.2, 3.0, h=1.8, color=RECEPTOR)
    c.circle((-3.2, 4.4), 0.24, fill=tint(SIGNAL, 0.25), color=SIGNAL, width=1.1)
    c.arrow((-3.2, 4.0), (-3.2, 4.9), color=SIGNAL, width=1.1)
    scissors(c, (-2.4, 4.0))
    c.label((-3.2, 5.2), "1", pos="above", color="ink")

    # 2. the G protein cuts its GTP and rejoins
    gprotein(c, (-3.4, 1.0), slide=0.0)
    c.circle((-1.95, 1.0), 0.26, fill=tint(ENERGY, 0.4), color=ENERGY, width=1.0)
    c.label((-1.95, 1.0), r"\mathrm{GDP}", pos="center", color=ENERGY, size="footnotesize")
    scissors(c, (-1.7, 1.7))
    c.label((-4.2, 1.6), "2", pos="above", color="ink")

    # 3. a phosphodiesterase cuts the ring of cyclic AMP into a straight, dead form
    c.circle((0.2, 1.1), 0.2, fill=None, color=MESSENGER, width=1.6)          # the ring
    c.arrow((0.6, 1.1), (1.3, 1.1), color=ENZYME, width=1.0)
    c.segment((1.6, 1.1), (2.4, 1.1), color=MESSENGER, width=1.6)             # the straight, dead form
    scissors(c, (0.95, 1.9))
    c.text((1.0, 0.3), "phosphodiesterase", pos="below", color=ENZYME, math=False)
    c.label((0.2, 2.1), "3", pos="above", color="ink")

    # 4. a phosphatase pulls the phosphate tags off the target protein
    c.circle((4.2, 1.0), 0.42, fill=None, color="ink", width=1.2)            # the target protein
    c.circle((4.6, 1.7), 0.22, fill=tint(ENERGY, 0.4), color=ENERGY, width=1.0)
    c.label((4.6, 1.7), r"\mathrm{P}", pos="center", color=ENERGY, size="footnotesize")
    c.arrow((4.75, 1.95), (5.3, 2.5), color=ENZYME, width=1.0)               # pulled off
    scissors(c, (4.6, 2.5))
    c.text((4.2, 0.2), "phosphatase", pos="below", color=ENZYME, math=False)
    c.label((4.2, 2.9), "4", pos="above", color="ink")
