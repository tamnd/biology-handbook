"""C1, Chapter 12, fig:calcium-spike. Calcium as a second messenger: the level in the cytoplasm rests very low, then
jumps in sharp, evenly spaced spikes, so the rate of spikes can carry the message. Below the trace, the same cell is
drawn dark at rest, bright at a spike and dark again. No numbers are printed; the rest level is very low by design. A
drawing of our own, not to scale."""

import numpy as np

from _c1_kit import plot_in
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib import physics as ph
from bhb.figlib import tint
from _c1_12 import MESSENGER, lead


CODE = "C1"

REST = 0.4                      # a very low resting level, by design
PEAK = 5.6
SPIKES = (2.0, 6.0, 10.0)       # evenly spaced spikes
WIDTH = 0.33                    # each spike is sharp


def trace(t):
    y = REST
    for s in SPIKES:
        y += (PEAK - REST) * np.exp(-((t - s) / WIDTH) ** 2)
    return y


@figure("c1-12-calcium-spike", size=(3.97, 3.0), alt="A graph of the calcium level in the cytoplasm against time. The level rests very low, then rises in three "
            "tall, sharp, evenly spaced spikes, each falling back to the low rest level with a pause between. Below "
            "the graph the same cell is drawn three times: dark at rest, bright teal at a spike, and dark again at "
            "rest.")
def calcium_spike(c):
    f = plot_in(c, 3.97, 3.0, (0, 12), (0, 6.2), "", "calcium", foot=0.95, right=0.7, xticks=[], yticks=[])
    f.curve(trace, 0, 12, color=MESSENGER, width=1.4, n=600)
    c.text((3.97 - 0.12 - 0.7 + 0.18, f(0, 0)[1]), "time", pos="right", gap=0)
    lead(c, f(3.85, 1.35), f(4.1, 0.47))
    c.text(f(3.85, 1.4), "rest", pos="above", color="muted", gap=0)
    for x, bright in ((0.7, False), (6.0, True), (11.4, False)):
        p = (f(x, 0)[0], 0.44)
        c.segment(f(x, trace(x)), (p[0], p[1] + 0.27), color="muted", width=0.6, dash="dotted")
        cell = shape.place(shape.blob(0.36, 0.22, rough=0.06, rs=shape.rng("bright cell")), p)
        if bright:
            for a in range(0, 360, 30):
                u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
                if a != 90:
                    c.segment(p + u * (0.42, 0.28), p + u * (0.49, 0.34), color=MESSENGER, width=0.9)
        c.polygon(cell, fill=tint(MESSENGER, 0.65) if bright else tint("ink", 0.45), color=MESSENGER if bright else "ink", width=1.1)
        c.circle(p + np.array([0.05, 0.01]), 0.07, fill=tint(MESSENGER, 0.35) if bright else tint("ink", 0.25), color=None)
        c.text((p[0], 0.13), "bright" if bright else "dark", pos="below", color=MESSENGER if bright else "muted", gap=1)
