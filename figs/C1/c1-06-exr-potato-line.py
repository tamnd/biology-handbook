"""C1, Chapter 6, fig:exr-potato-line. For the reading exercise: percent change in mass against sugar concentration, falling from about +18 percent in pure water to about -22 percent at 0.5 mol/L and crossing zero near 0.29 mol/L. The gain is smaller than the loss because the wall caps the swelling, so the curve bends. These numbers are invented for the exercise. A drawing of our own."""

import numpy as np

from _c1_kit import plot_in
import bhb.figlib.physics as ph
from bhb.figlib import figure
from _c1_06 import sugar

CODE = "C1"

CONCS = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]       # mol/L of sugar
CROSS = 0.29                                  # mol/L where the line crosses zero (invented)
R, T = 8.314, 293.0
# The invented crossing turns into an osmotic pressure of about 0.71 MPa by van't Hoff.
PI = CROSS * 1000 * R * T
assert round(PI / 1e6, 2) == 0.71

# A gentle curve through (0, +18), (0.29, 0) and (0.5, -22): the wall caps the gain, so it bends.
A, B, C = -85.38, -37.31, 18.0
assert round(A * CROSS**2 + B * CROSS + C, 1) == 0.0
assert round(A * 0.5**2 + B * 0.5 + C) == -22


def y_of(x):
    return A * x**2 + B * x + C


@figure("c1-06-exr-potato-line", size=(3.45, 2.9),
        alt="A graph of percent change in mass against sugar concentration from 0 to 0.5 moles per litre, the axis from minus 25 to plus 20 percent. Points fall along a gentle curve from about plus 18 percent at zero to about minus 22 percent at 0.5, crossing zero near 0.29 moles per litre, marked by a dashed vertical line.")
def exr_potato_line(c):
    f = plot_in(c, 3.45, 2.9, (0, 0.5), (-25, 20), x="sugar (mol/L)", y="change in mass (\\%)", left=0.36, right=0.2,
                xticks=CONCS, yticks=[-25, -20, -15, -10, -5, 0, 5, 10, 15, 20])
    c.segment(f(0, 0), f(0.5, 0), color="ink", width=0.8)
    c.segment(f(CROSS, -25), f(CROSS, 20), color="accent", width=1.0, dash="dashed")
    c.label(f(CROSS, 17.6), r"0.29", pos="right", color="accent")
    c.path([f(x, y_of(x)) for x in np.linspace(0, 0.5, 41)], color="ink", width=1.2)
    rng = np.random.default_rng(11)
    for x in CONCS:
        c.point(f(x, y_of(x) + rng.normal(0, 0.8)), color="ink")
