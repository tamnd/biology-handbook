"""C1, Chapter 12, fig:amplification-cascade. A funnel of four rows that grows wider downward, so one signal becomes a
hundred million. Row 1, one lit receptor. Row 2, several G proteins it switches on. Row 3, one adenylyl cyclase making
many rings of cyclic AMP. Row 4, many kinase molecules, each tagging many target enzymes, which each change many sugar
molecules. The running count grows from 1 to about ten to the eighth. A drawing of our own, not to scale.

Numbers: the example factors of ex:amplify, 10 x 1000 x 100 x 100 = 10^8; the overall about 10^8 is the rule of thumb
of alberts2023."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import (ENZYME, GPROTEIN, MESSENGER, RECEPTOR, RESPONSE, seven_helix,
                    signal_dot)

CODE = "C1"

ROWS = (7.5, 5.0, 2.5, 0.0)     # the y of each row, top to bottom


def spread(y, half):
    """Evenly spaced x positions across a row of half-width `half`, more of them lower down."""
    n = {7.5: 1, 5.0: 4, 2.5: 7, 0.0: 11}[y]
    if n == 1:
        return np.array([0.0])
    return np.linspace(-half, half, n)


@figure("c1-12-amplification-cascade", size=(5.3, 3.4),
        alt="A downward funnel of four rows. Row one, a single lit receptor with a rust-red signal molecule outside, "
            "counted as one. Row two, several green G proteins, about ten. Row three, one olive adenylyl cyclase "
            "making many teal rings of cyclic AMP, about ten thousand. Row four, many kinases tagging many enzymes "
            "that change many orange sugar molecules, about a hundred million. The funnel widens at each step, and the "
            "running count grows from one to about ten to the eighth.")
def amplification_cascade(c):
    # the funnel walls
    c.path([(-0.8, ROWS[0] + 0.9), (-6.0, ROWS[3] - 0.9)], color="light", width=1.1)
    c.path([(0.8, ROWS[0] + 0.9), (6.0, ROWS[3] - 0.9)], color="light", width=1.1)

    # row 1: one lit receptor
    seven_helix(c, 0.0, ROWS[0], h=1.4, color=RECEPTOR, lit=True, pocket=False)
    signal_dot(c, (0.0, ROWS[0] + 1.0), r=0.22, key=False)
    c.text((0.0, ROWS[0] - 1.0), "one receptor", pos="below", color=RECEPTOR, math=False)

    # row 2: several G proteins
    for x in spread(ROWS[1], 2.4):
        c.circle((x, ROWS[1]), 0.3, fill=tint(GPROTEIN, 0.35), color=GPROTEIN, width=1.0)
    c.text((0.0, ROWS[1] - 1.0), "G proteins", pos="below", color=GPROTEIN, math=False)

    # row 3: one cyclase, many cyclic AMP rings
    c.rounded_rect(-0.5, ROWS[2] - 0.45, 0.5, ROWS[2] + 0.45, 0.2, fill=None, color=ENZYME, width=2.0)
    for x in spread(ROWS[2], 4.0):
        if abs(x) > 0.6:
            c.circle((x, ROWS[2]), 0.18, fill=None, color=MESSENGER, width=1.4)
    c.text((0.0, ROWS[2] - 1.0), "cyclic AMP", pos="below", color=MESSENGER, math=False)

    # row 4: many kinases, enzymes and sugars
    for x in spread(ROWS[3], 5.6):
        c.circle((x, ROWS[3]), 0.2, fill=tint(RESPONSE, 0.3), color=RESPONSE, width=1.0)
    c.text((0.0, ROWS[3] - 1.0), "sugar molecules", pos="below", color=RESPONSE, math=False)

    # the running count on the right
    counts = ((ROWS[0], r"1"), (ROWS[1], r"\sim 10"), (ROWS[2], r"\sim 10^4"), (ROWS[3], r"\sim 10^8"))
    for y, txt in counts:
        c.label((6.8, y), txt, pos="right", color="ink")
    c.text((6.8, ROWS[3] - 1.4), "about 100 million", pos="below right", color="muted", math=False)
