"""C1, Chapter 12, fig:exr-timing. A reading task: two heart-rate responses after a step increase in the signal at
time 0. The shape follows ev:heart-rate-timing, a short delay then a rise like one minus an exponential to a plateau,
but the readings here are MADE UP for the exercise, not measured. Curve A climbs to a high level; curve B
starts and settles sooner, at a lower level, as the weak signal does in the study. A drawing of our own, not to scale on the rate axis."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure
from _c1_12 import lead

CODE = "C1"

# Made-up readings for the exercise (not from a source): delay in seconds, time constant in seconds, plateau in
# arbitrary rate units. The shape, a delay then a first-order rise, follows ev:heart-rate-timing.
D_A, TAU_A, TOP_A = 0.7, 1.6, 5.0        # "strong": high level, settles later
D_B, TAU_B, TOP_B = 0.4, 1.1, 3.4        # "weak": lower level, settles sooner
BASE = 1.0


def rise(delay, tau, level):
    def f(t):
        if t <= delay:
            return BASE
        return BASE + (level - BASE) * (1.0 - np.exp(-(t - delay) / tau))
    return f


@figure("c1-12-exr-timing", size=(3.71, 2.6), alt="A graph of heart rate against time from 0 to 12 seconds, with made-up readings for an exercise. A step "
            "arrow at time zero marks the start of the signal. Curve A, marked strong, stays flat for about 0.7 "
            "seconds then rises steeply and levels off by about 6 seconds at a high rate. Curve B, marked weak, stays "
            "flat for about 0.4 seconds then rises and levels off by about 4 seconds at a lower rate.")
def exr_timing(c):
    f = plot_in(c, 3.71, 2.6, (0, 12), (0, 6), "time (s)", "heart rate", xticks=[0, 3, 6, 9, 12], yticks=[])
    c.arrow(f(0.0, 0.05), f(0.0, 0.92), color="accent", width=1.4)
    f.curve(rise(D_A, TAU_A, TOP_A), 0, 12, color="ink", width=1.5, n=400)
    f.curve(rise(D_B, TAU_B, TOP_B), 0, 12, color="muted", width=1.5, n=400)
    c.text(f(10.5, 5.02), "A, strong", pos="above", gap=2)
    c.text(f(10.5, 3.15), "B, weak", pos="below", color="muted", gap=2)
    lead(c, f(0.38, 5.55), f(0.05, 0.8))
    c.text(f(0.45, 5.65), "signal on", pos="right", color="accent", gap=0)
