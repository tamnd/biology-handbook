"""C1, Chapter 12, fig:calcium-spike. Calcium as a second messenger: the level in the cytoplasm rests very low, then
jumps in sharp, evenly spaced spikes, so the rate of spikes can carry the message. Below the trace, the same cell is
drawn dark at rest, bright at a spike and dark again. No numbers are printed; the rest level is very low by design. A
drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import physics as ph
from bhb.figlib import tint

from _c1_12 import MESSENGER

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


@figure("c1-12-calcium-spike", size=(3.97, 2.9), aspect="auto",
        alt="A graph of the calcium level in the cytoplasm against time. The level rests very low, then rises in three "
            "tall, sharp, evenly spaced spikes, each falling back to the low rest level with a pause between. Below "
            "the graph the same cell is drawn three times: dark at rest, bright teal at a spike, and dark again at "
            "rest.")
def calcium_spike(c):
    f = ph.Frame(c, (0, 12), (0, 6.4), box=(0, 2.4, 12, 8.4))
    f.axes(r"\text{time}", r"\text{calcium}", "", "", xticks=[], yticks=[])
    f.curve(trace, 0, 12, color=MESSENGER, width=1.4, n=600)
    c.text(f(0.2, REST + 0.3), "rest", pos="right", color="muted", math=False)

    # the same cell at three moments: dark, bright, dark; linked to the trace by a thin tick
    for x, bright in ((1.0, False), (6.0, True), (11.0, False)):
        cen = f(x, -1.3)
        c.circle(cen, 0.7, fill=tint(MESSENGER, 0.3) if bright else None,
                 color=MESSENGER if bright else "muted", width=1.4 if bright else 1.0)
        c.text((cen[0], cen[1] - 0.95), "bright" if bright else "dark",
               pos="below", color=MESSENGER if bright else "muted", math=False)
        c.segment(f(x, 0), (cen[0], cen[1] + 0.75), color="light", width=0.7, dash="dotted")
