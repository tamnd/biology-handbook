"""F2, Chapter 7, fig:serial-dilution. A tenfold serial dilution: each step takes one part into nine parts of water.

Each tube holds one tenth of the concentration of the tube before it, so the colour of a dye fades by a factor of
ten at each step. After five steps the concentration is one ten-thousandth of the start. A colour that follows
concentration is the basis of the home colorimeter lab.
"""

from _f2_07 import CODE, w
from bhb.figlib import figure, tint

import numpy as np

STEPS = [("stock", "$c$"), ("$1/10$", "$c/10$"), ("$1/100$", "$c/100$"), ("$1/1000$", "$c/1000$"),
         ("$1/10000$", "$c/10000$")]


def tube(c, x, fill):
    """A test tube at x, 0.4 inches wide and 1.2 high, filled to 0.9."""
    r = 0.2
    bow = [(x + r * np.cos(t), r + r * np.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 40)]
    c.polygon([(x - r, 0.9)] + bow + [(x + r, 0.9)], color=None, fill=fill)
    c.segment((x - r, 0.9), (x + r, 0.9), width=0.7)
    c.path([(x - r - 0.05, 1.2), (x - r, 1.17)] + bow + [(x + r, 1.17), (x + r + 0.05, 1.2)], width=1.1)


@figure("f2-07-serial-dilution", size=(w(0.95), 2.1),
        alt="A row of five test tubes. The first, labelled stock, holds a deeply coloured dye at concentration c."
            " Each tube to the right is paler than the one before, because each arrow to the next tube stands for 1"
            " part taken into 9 parts of water, as a note below says. The tubes are marked c, c over 10, c over 100,"
            " c over 1000 and c over 10000. The colour fades by a factor of ten at each step, so after five tubes it"
            " is one ten-thousandth of the start.")
def serial_dilution(c):
    for i, (share, conc) in enumerate(STEPS):
        x = 1.1 * i
        tube(c, x, tint("signal", (0.0, 0.35, 0.62, 0.8, 0.92)[i]))
        c.text((x, 1.25), share, pos="above")
        c.text((x, -0.03), conc, pos="below")
        if i:
            c.arrow((x - 0.8, 0.55), (x - 0.3, 0.55), width=1.2)
    c.text((2.2, -0.28), "each step: 1 part into 9 parts of water", pos="below")
