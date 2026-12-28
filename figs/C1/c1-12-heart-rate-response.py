"""C1, Chapter 12, fig:heart-rate-response. The heart rate after a step increase in the sympathetic signal, after
ev:heart-rate-timing. Each curve waits a short delay, then rises like a first-order process to a plateau. The strong
signal climbs higher; the weak one starts and settles a little sooner, at a lower level. The delay and the time constant are the fitted numbers of
mokrane1998; the heart-rate axis is in arbitrary units. A drawing of our own, not to scale on the rate axis."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure
from _c1_12 import lead

CODE = "C1"

# Fitted numbers of mokrane1998 (numbers.yaml: heart-rate-response-delay, -time-constant).
D_STRONG, TAU_STRONG = 0.7, 2.1        # moderate to strong stimulation
D_WEAK, TAU_WEAK = 0.4, 1.1            # weak stimulation
assert (D_STRONG, TAU_STRONG) == (0.7, 2.1)
assert (D_WEAK, TAU_WEAK) == (0.4, 1.1)

BASE, PLATEAU = 1.0, 5.0               # arbitrary rate units: a baseline and a new, higher level


def rise(delay, tau, level):
    def f(t):
        if t <= delay:
            return BASE
        return BASE + (level - BASE) * (1.0 - np.exp(-(t - delay) / tau))
    return f


@figure("c1-12-heart-rate-response", size=(4.24, 2.7), alt="A graph of heart rate in arbitrary units against time from 0 to 20 seconds. A step arrow at time zero "
            "marks the start of stimulation. Two curves each stay flat for a short delay, then rise like one minus "
            "an exponential to a plateau. The strong curve has a delay of 0.7 seconds and a time constant of 2.1 "
            "seconds, marked on the graph; the weak curve starts to rise a little "
            "earlier and levels off sooner, at a lower rate.")
def heart_rate_response(c):
    f = plot_in(c, 4.24, 2.7, (0, 20), (0, 6), "time (s)", "heart rate", xticks=[0, 5, 10, 15, 20], yticks=[])
    c.arrow(f(0.0, 0.05), f(0.0, 0.92), color="accent", width=1.4)
    f.curve(rise(D_WEAK, TAU_WEAK, 4.0), 0, 20, color="muted", width=1.5, n=500)
    f.curve(rise(D_STRONG, TAU_STRONG, PLATEAU), 0, 20, color="ink", width=1.5, n=500)
    c.text(f(17.6, 5.02), "strong signal", pos="above", gap=2)
    c.text(f(17.6, 3.98), "weak signal", pos="below", color="muted", gap=2)
    y = BASE + (PLATEAU - BASE) * (1.0 - np.exp(-1.0))
    a, b = D_STRONG, D_STRONG + TAU_STRONG
    c.segment(f(a, 0), f(a, y + 0.0), color="accent", width=0.8, dash="dashed")
    c.segment(f(b, 0), f(b, y), color="accent", width=0.8, dash="dashed")
    c.point(f(b, y), color="accent", r=1.6)
    c.arrow(f(a, 0.45), f(b, 0.45), color="accent", both=True)
    lead(c, f(3.6, 1.1), f(2.4, 0.55))
    c.label(f(3.7, 1.15), r"\tau=2.1\ \mathrm{s}", pos="right", color="accent", gap=0)
    lead(c, f(3.6, 2.05), f(a + 0.05, 1.5))
    c.label(f(3.7, 2.1), r"t_\mathrm{d}=0.7\ \mathrm{s}", pos="right", color="accent", gap=0)
    lead(c, f(0.9, 5.6), f(0.08, 0.8))
    c.text(f(1.0, 5.65), "signal on", pos="right", color="accent", gap=0)
