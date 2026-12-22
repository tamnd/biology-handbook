"""C1, Chapter 12, fig:summary. The whole chapter on one page. Across the top, the four parts named in order. In the
middle, the cyclic AMP relay as a funnel that widens from one receptor to about a hundred million sugar molecules.
Below, a loop of off-switches returns the cell to rest. Along the bottom, five small icons for the other signals: a
bacterium, taste, the eye, insulin and nerve to muscle. A drawing of our own, not to scale.

Numbers: about 10^8, the rule of thumb of alberts2023."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import (GPROTEIN, MESSENGER, RECEPTOR, RELAY_INK, RESPONSE, SIGNAL,
                    seven_helix, signal_dot)

CODE = "C1"

PARTS = (("signal molecule", SIGNAL, 1.5), ("receptor", RECEPTOR, 1.0), ("relay", RELAY_INK, 0.9),
         ("response", RESPONSE, 1.1))


@figure("c1-12-summary", size=(5.03, 3.5),
        alt="A one-page summary. Across the top, four labelled stops in order: signal molecule, receptor, relay, "
            "response. In the middle, the cyclic AMP relay as a funnel widening from one receptor through G proteins "
            "and teal cyclic AMP rings to many orange sugar molecules, marked about ten to the eighth. Below, a dashed "
            "loop marked switch off returns to rest. Along the bottom, five small icons label the other signals: a "
            "bacterium, taste, the eye, insulin and nerve to muscle.")
def summary(c):
    # the four parts named in order, across the top
    xs = (1.7, 4.6, 7.4, 10.2)
    for x, (text, col, half) in zip(xs, PARTS):
        c.rounded_rect(x - half, 9.0, x + half, 9.9, 0.2, color=col, width=1.1)
        c.text((x, 9.45), text, pos="center", color=col, math=False)
    for (a, (_, _, ha)), (b, (_, _, hb)) in zip(zip(xs, PARTS), list(zip(xs, PARTS))[1:]):
        c.arrow((a + ha, 9.45), (b - hb, 9.45), color=RELAY_INK, width=1.0)

    # the funnel: one receptor down to many sugars
    cx = 5.8
    seven_helix(c, cx, 7.9, h=1.1, color=RECEPTOR, lit=True, pocket=False)
    signal_dot(c, (cx, 8.7), r=0.18, key=False)
    c.path([(cx - 0.9, 7.6), (cx - 4.2, 4.6)], color="light", width=1.0)
    c.path([(cx + 0.9, 7.6), (cx + 4.2, 4.6)], color="light", width=1.0)
    for x in np.linspace(cx - 1.2, cx + 1.2, 3):
        c.circle((x, 6.7), 0.22, fill=tint(GPROTEIN, 0.35), color=GPROTEIN, width=0.9)
    for x in np.linspace(cx - 2.4, cx + 2.4, 6):
        c.circle((x, 5.7), 0.16, fill=None, color=MESSENGER, width=1.3)
    for x in np.linspace(cx - 3.8, cx + 3.8, 10):
        c.circle((x, 4.7), 0.16, fill=tint(RESPONSE, 0.3), color=RESPONSE, width=0.9)
    c.label((cx + 4.4, 4.7), r"\sim 10^8", pos="right", color="ink")
    c.text((cx + 4.4, 5.7), "cyclic AMP", pos="right", color=MESSENGER, math=False)
    c.text((cx + 4.4, 6.7), "G proteins", pos="right", color=GPROTEIN, math=False)

    # the loop of off-switches, back to rest
    c.path([(cx + 4.2, 4.3), (cx + 4.4, 3.3), (cx - 4.4, 3.3), (cx - 4.0, 4.3)],
           color="muted", dash="dashed", arrow="->")
    c.text((cx, 3.3), "switch off, back to rest", pos="below", color="muted", math=False)

    # five small icons for the other signals, along the bottom
    icons(c, 1.0, 1.2, "bacterium")
    icons(c, 3.4, 1.2, "taste")
    icons(c, 5.8, 1.2, "eye")
    icons(c, 8.2, 1.2, "insulin")
    icons(c, 10.6, 1.2, "nerve to muscle")


def icons(c, x, y, kind):
    """A tiny icon for one of the other signals, with its label below."""
    if kind == "bacterium":
        c.circle((x, y), 0.4, fill=tint("ink", 0.9), color="muted", width=1.0)
        c.path([(x + 0.4, y), (x + 0.8, y + 0.2), (x + 0.6, y - 0.2), (x + 1.0, y)], color="muted", width=1.0)
    elif kind == "taste":
        c.arc((x, y - 0.2), 0.45, 20, 160)
        c.circle((x, y + 0.1), 0.12, fill=tint(SIGNAL, 0.25), color=SIGNAL, width=1.0)
    elif kind == "eye":
        c.arc((x, y), 0.5, 20, 160)
        c.arc((x, y + 0.5), 0.5, 200, 340)
        c.circle((x, y + 0.18), 0.14, fill="ink", color="ink", width=1.0)
    elif kind == "insulin":
        c.circle((x, y), 0.4, fill=tint("ink", 0.9), color="muted", width=1.0)
        signal_dot(c, (x, y + 0.6), r=0.12, key=False)
    else:
        c.path([(x - 0.4, y + 0.3), (x - 0.1, y - 0.1), (x + 0.1, y + 0.3), (x + 0.4, y - 0.1)],
               color="muted", width=1.1)
        for dy in (-0.3, -0.45):
            c.segment((x - 0.4, y + dy), (x + 0.4, y + dy), color=RESPONSE, width=1.1)
    c.text((x, y - 0.7), kind, pos="below", color="ink", math=False)
