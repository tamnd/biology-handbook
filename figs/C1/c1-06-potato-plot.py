"""C1, Chapter 6, fig:potato-plot. The simulated result of the potato lab: percent change in mass against sugar concentration. The line crosses zero near 0.27 mol/L, the strength of the potato, close to the 0.29 mol/L expected from its measured osmotic pressure (bland1985). The crossing marks where a strip neither gains nor loses. A drawing of our own; the points are simulated."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure, tint

CODE = "C1"

CONCS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]           # mol/L of sucrose
MEANS = [13, 8, 4, -2, -7, -11]                   # percent change in mass (simulated)
CROSS = 0.27                                      # mol/L where the line crosses zero
R, T = 8.314, 293.0                               # gas constant, room temperature (K)
# The crossing turns into an osmotic pressure by van't Hoff: 0.27 mol/L is about 0.66 MPa.
PI = CROSS * 1000 * R * T
assert round(PI / 1e6, 2) == 0.66


@figure("c1-06-potato-plot", size=(4.24, 3.1),
        alt="A graph of percent change in mass against sugar concentration from 0 to 0.5 moles per litre. Five pale points at each concentration with a mean and an error bar, falling from about plus 13 percent to minus 11 percent. A straight line through the means crosses zero near 0.27 moles per litre, marked by a dashed vertical line reading matches the potato.")
def potato_plot(c):
    f = plot_in(c, 4.24, 3.1, (0, 0.5), (-15, 15), x="sugar (mol/L)", y="change in mass (\\%)", left=0.36, right=0.2,
                xticks=CONCS, yticks=[-15, -10, -5, 0, 5, 10, 15])
    c.segment(f(0, 0), f(0.5, 0), color="ink", width=0.8)
    # The crossing, the one key result, in the accent.
    c.segment(f(CROSS, -15), f(CROSS, 15), color="accent", width=1.0, dash="dashed")
    c.text(f(CROSS, 13.2), "matches the potato", pos="right", color="accent")
    # Five pale points per cup, with a mean marker and an error bar.
    rng = np.random.default_rng(7)
    for x, m in zip(CONCS, MEANS):
        noise = rng.normal(0, 1.6, 5)
        noise = 1.6 * (noise - noise.mean()) / noise.std(ddof=1)  # the five points have the mean of the table and a spread of 1.6
        assert abs(np.mean(m + noise) - m) < 1e-9 and min(m + noise) > -15
        for y in m + noise:
            c.circle(f(x, y), 0.035, fill=tint("muted", 0.35), color=None)
    f.errorbars(CONCS, MEANS, yerr=1.6)
    # The trend line through the means, crossing zero at the matching concentration.
    slope, top = np.polyfit(CONCS, MEANS, 1)
    assert round(-top / slope, 2) == CROSS
    c.path([f(0, top), f(0.5, top + 0.5 * slope)], color="ink", width=1.2)
