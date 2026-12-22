"""C1, Chapter 12, fig:heart-rate-response. The heart rate after a step increase in the sympathetic signal, after
ev:heart-rate-timing. Each curve waits a short delay, then rises like a first-order process to a plateau. The strong
signal has the shorter delay and the faster rise. The delay and the time constant are the fitted numbers of
mokrane1998; the heart-rate axis is in arbitrary units. A drawing of our own, not to scale on the rate axis."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph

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


@figure("c1-12-heart-rate-response", size=(4.24, 2.7), aspect="auto",
        alt="A graph of heart rate in arbitrary units against time from 0 to 20 seconds. A step arrow at time zero "
            "marks the start of stimulation. Two curves each stay flat for a short delay, then rise like one minus "
            "an exponential to a plateau. The strong curve has a delay of 0.7 seconds and a time constant of 2.1 "
            "seconds, marked on the graph; the weak curve rises more slowly.")
def heart_rate_response(c):
    f = ph.Frame(c, (0, 20), (0, 6), box=(0, 0, 12, 7.2))
    f.axes(r"\text{time}", r"\text{heart rate}", "s", "", xticks=[0, 5, 10, 15, 20], yticks=[])

    # the step that starts the stimulation, at time 0
    c.arrow(f(0.0, 4.9), f(0.0, 5.7), color="muted", width=1.0)
    c.text(f(0.7, 5.5), "signal on", pos="right", color="muted")

    f.curve(rise(D_WEAK, TAU_WEAK, 4.0), 0, 20, color="ink")
    f.curve(rise(D_STRONG, TAU_STRONG, PLATEAU), 0, 20, color="ink")
    c.text(f(14, 5.2), "strong", pos="right")
    c.text(f(14, 3.4), "weak", pos="right", color="muted")

    # mark the delay and the time constant on the strong curve, in the accent
    c.segment(f(D_STRONG, 0), f(D_STRONG, BASE), color="accent", width=1.0, dash="dashed")
    c.label(f(D_STRONG, 0.35), r"t_\mathrm{d}=0.7\ \mathrm{s}", pos="right", color="accent", size="footnotesize")
    y_tau = BASE + (PLATEAU - BASE) * (1.0 - np.exp(-1.0))    # one time constant after the delay
    c.segment(f(D_STRONG, y_tau), f(D_STRONG + TAU_STRONG, y_tau), color="accent", width=1.0)
    c.label(f(D_STRONG + TAU_STRONG, y_tau), r"\tau=2.1\ \mathrm{s}", pos="right", color="accent",
            size="footnotesize")
