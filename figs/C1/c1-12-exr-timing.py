"""C1, Chapter 12, fig:exr-timing. A reading task: two heart-rate responses after a step increase in the signal at
time 0. The shape follows ev:heart-rate-timing, a short delay then a rise like one minus an exponential to a plateau,
but the readings here are MADE UP for the exercise, not measured. Curve A rises fast to a high level; curve B waits
longer and settles lower. A drawing of our own, not to scale on the rate axis."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

CODE = "C1"

# Made-up readings for the exercise (not from a source): delay in seconds, time constant in seconds, plateau in
# arbitrary rate units. The shape, a delay then a first-order rise, follows ev:heart-rate-timing.
D_A, TAU_A, TOP_A = 0.7, 1.6, 5.0        # "strong": short wait, fast rise, high level
D_B, TAU_B, TOP_B = 1.5, 3.0, 3.4        # "weak": long wait, slow rise, lower level
BASE = 1.0


def rise(delay, tau, level):
    def f(t):
        if t <= delay:
            return BASE
        return BASE + (level - BASE) * (1.0 - np.exp(-(t - delay) / tau))
    return f


@figure("c1-12-exr-timing", size=(3.71, 2.7), aspect="auto",
        alt="A graph of heart rate against time from 0 to 12 seconds, with made-up readings for an exercise. A step "
            "arrow at time zero marks the start of the signal. Curve A, marked strong, stays flat for about 0.7 "
            "seconds then rises steeply and levels off by about 6 seconds at a high rate. Curve B, marked weak, stays "
            "flat for about 1.5 seconds then rises more slowly and levels off later at a lower rate.")
def exr_timing(c):
    f = ph.Frame(c, (0, 12), (0, 6), box=(0, 0, 12, 7.2))
    f.axes(r"\text{time}", r"\text{heart rate}", "s", "", xticks=[0, 3, 6, 9, 12], yticks=[])

    c.arrow(f(0.0, 4.9), f(0.0, 5.7), color="muted", width=1.0)
    c.text(f(0.6, 5.5), "signal on", pos="right", color="muted")

    f.curve(rise(D_A, TAU_A, TOP_A), 0, 12, color="ink")
    f.curve(rise(D_B, TAU_B, TOP_B), 0, 12, color="ink")
    c.text(f(9.4, 4.9), "A strong", pos="right")
    c.text(f(9.4, 3.0), "B weak", pos="right", color="muted")
