"""C1, Chapter 10, fig:chase-track (01-the-chase.md). The cell makes directed progress while a loose molecule only
wanders. Our own drawing. One unit is one micrometre."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import crooked, signal_rings

CODE = "C1"

GAIN = 18.0            # the cell gains ground at about 18 um/min (skoge2016)


@figure("c1-10-chase-track", size=(4.25, 2.6),
        alt="A rod bacterium at the right gives off faint fading rings. A white blood cell at the left leaves a "
            "crooked track of dots that drifts steadily right towards the bacterium. A thin crooked arrow in a corner "
            "marks the much shorter wander of a free molecule in the same time.")
def chase_track(c):
    assert GAIN == 18.0
    # the bacterium and its signal, ahead on the right
    bx, by = 15.0, 2.0
    signal_rings(c, (bx, by), n=4, step=1.6)
    c.rounded_rect(bx - 1.0, by - 0.4, bx + 1.0, by + 0.4, 0.4, fill=tint("ink", 0.6), color="ink", width=0.8)
    c.text((bx, by - 1.3), "bacterium", pos="below")
    # the crooked but rightward track of the cell, drawn as dots and short segments
    rng = np.random.default_rng(3)
    n = 16
    xs = np.linspace(-1.5, 11.5, n)
    ys = 1.0 + np.cumsum(rng.normal(0.0, 0.7, n)) * 0.5 + np.linspace(0, 1.2, n)
    track = np.stack([xs, ys], axis=1)
    c.path(track, color="muted", width=0.9)
    for p in track:
        c.point(p, color="ink", r=1.4)
    c.point(track[-1], color="accent", r=2.4)
    c.text((-1.5, 1.0), "white blood cell", pos="above")
    c.label((11.5, ys[-1] + 0.2), r"18\ \mu\mathrm{m/min}", pos="above", color="accent")
    # the corner: how far a loose molecule wanders in the same time, much less
    c.rounded_rect(-2.0, -2.6, 4.0, -0.6, 0.15, color="muted", width=0.7)
    crooked(c, (-1.2, -1.6), (0.6, -1.4), amp=0.3, waves=5, width=0.9)
    c.text((1.0, -1.6), "a free molecule", pos="right", color="muted")
    c.text((1.0, -2.2), "in the same time", pos="right", color="muted")
