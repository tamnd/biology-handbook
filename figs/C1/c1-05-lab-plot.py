"""C1, Chapter 5, fig:lab-plot. The beetroot result: the red pigment that leaks from the cut cores against the bath
temperature. The leak is flat to about 40 degrees, climbs steeply from 40 to 60, then levels near 9.

The six means are the simulated table of the chapter (0.4, 0.6, 1.0, 4.1, 8.4, 9.5). The five cores of each bath are
drawn from a normal spread about the mean with a fixed seed, so the error bars are the same each time. The smooth
curve is a logistic through the points. The rust accent marks the control at 20 degrees."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import WIDE, figure

from _c1_05 import CODE  # noqa: F401

ACCENT = "accent"


@figure("c1-05-lab-plot", size=(WIDE, 2.8), alt="A plot of colour score from 0 to 10 against bath temperature from 20 to 70 degrees. The points stay near "
            "zero to 40 degrees, climb steeply between 40 and 60, and level near 9 by 70. A smooth S-shaped curve "
            "runs through the points, which carry error bars from five cores. The point at 20 degrees is marked "
            "control.")
def lab_plot(c):
    temps = [20, 30, 40, 50, 60, 70]
    means = [0.4, 0.6, 1.0, 4.1, 8.4, 9.5]
    assert temps == [20, 30, 40, 50, 60, 70]
    assert means == [0.4, 0.6, 1.0, 4.1, 8.4, 9.5]

    rng = np.random.default_rng(12)
    errs = []
    for mu in means:                              # five cores per bath, a normal spread about the mean
        cores = np.clip(rng.normal(mu, 0.45, 5), 0, 10)
        errs.append(float(np.std(cores, ddof=1)))

    f = plot_in(c, WIDE, 2.8, (11, 73), (0, 10.5), x="temperature (°C)", y="colour score", xticks=temps,
                yticks=[0, 2, 4, 6, 8, 10])
    f.errorbars(temps[1:], means[1:], yerr=errs[1:], color="ink")

    def score(t):                                 # the logistic through the points
        return 9.6 / (1.0 + np.exp(-(t - 52.0) / 4.5))

    curve = [f(t, score(t)) for t in np.linspace(16, 73, 120)]
    c.path(curve, color="ink", width=1.4)

    f.errorbars([temps[0]], [means[0]], yerr=[errs[0]], color=ACCENT)
    c.label(f(temps[0], means[0] + 0.45), "control", pos="above", color=ACCENT, math=False)
