"""C1, Chapter 5, fig:exr-patch. An exercise plot: the share of fully mixed cells against time in a fusion
experiment. A lag, then a steep rise, then a plateau.

The numbers are made up for the problem, not measured. The reader reads off the half-mixed time where the dashed line
at 0.5 meets the curve, about 25 minutes, and has room below the curve to pencil in a second, slower curve for the
cold case, which is not drawn. The rust accent marks the half-mixed guide."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

from _c1_05 import CODE  # noqa: F401

ACCENT = "accent"
W = 3.44  # about 0.65 of the text block (0.65 x 5.3 in)


def share(t):
    """The made-up share of fully mixed cells at time t minutes: a lag, a steep rise, a plateau."""
    return 0.96 / (1.0 + np.exp(-(t - 24.0) / 5.5))


@figure("c1-05-exr-patch", size=(W, 2.7), aspect="auto",
        alt="A plot of the share of fully mixed cells from 0 to 1 against time from 0 to 60 minutes. The curve is near "
            "zero and flat to about 10 minutes, climbs steeply between 15 and 35 minutes, and flattens near 0.95 by "
            "50 minutes. A dashed line at 0.5 meets the curve at about 25 minutes. There is room below the curve for a "
            "second, slower curve that is not drawn.")
def exr_patch(c):
    # the half-mixed time, where the curve crosses 0.5
    t = np.linspace(0, 60, 6001)
    thalf = float(t[np.argmin(np.abs(share(t) - 0.5))])
    assert 24 <= thalf <= 26

    ph.plot_frame(c, 0, 60, 0, 1.0, x="time", y=r"share\ mixed", xunit="min",
                  xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 0.5, 1.0])
    curve = [(x, share(x)) for x in np.linspace(0, 60, 150)]
    c.path(curve, color="ink", width=1.5)

    # the dashed guide at 0.5 and the drop to the half-mixed time
    c.segment((0, 0.5), (thalf, 0.5), color=ACCENT, width=1.0, dash="dashed")
    c.segment((thalf, 0.5), (thalf, 0), color=ACCENT, width=1.0, dash="dashed")
    c.label((thalf, 0.5), "half mixed", pos="above right", color=ACCENT, math=False, size="small")
    c.label((42, 0.2), "room for the cold case", pos="center", color="muted", math=False, size="small")
