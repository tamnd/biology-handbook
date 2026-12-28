"""C1, Chapter 10, fig:chase-track (01-the-chase.md). The cell makes directed progress while a loose molecule only
wanders. Our own drawing. One unit is one micrometre."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_10 import WATER, bacterium, crooked, lead, neutrophil, signal_rings


CODE = "C1"

GAIN = 18.0            # the cell gains ground at about 18 um/min (skoge2016)


@figure("c1-10-chase-track", size=(4.28, 2.35),
        alt="A rod bacterium at the right gives off faint fading rings. A white blood cell at the left leaves a "
            "crooked track of dots that drifts steadily right towards the bacterium. A thin crooked arrow in a corner "
            "marks the much shorter wander of a free molecule in the same time.")
def chase_track(c):
    inches(c, 4.28, 2.35)
    prey = (3.32, 1.35)
    signal_rings(c, prey, (0.26, 0.45, 0.65, 0.85))
    bacterium(c, prey, 0.26)
    # Past places of the cell, one after each equal time; wrong turns, but ground gained.
    track = np.array([(0.2, 1.55), (0.42, 1.72), (0.6, 1.6), (0.66, 1.38), (0.9, 1.28), (1.08, 1.42), (1.3, 1.52), (1.42, 1.32), (1.64, 1.2),
                      (1.88, 1.28), (2.14, 1.36)])
    c.polyline(track, color="muted", width=1.0)
    for p in track[:-1]:
        c.point(tuple(p), color="ink", r=1.4)
    neutrophil(c, (2.24, 1.38), 0.5, angle=6, inside=False)
    lines(c, (2.2, 1.68), r"18 µm/min", pos="above", color="accent", gap=1.0)
    c.text((1.3, 1.74), "white blood cell", pos="above", gap=1.0)
    lead(c, (1.45, 1.76), (2.08, 1.45))
    c.text((0.06, 1.98), "past places", pos="right", color="mutedtext", gap=0)
    lead(c, (0.36, 1.9), (0.41, 1.75))
    lead(c, (prey[0], prey[1] - 0.93), (prey[0], prey[1] - 0.07))
    c.text((prey[0], prey[1] - 0.93), "bacterium", pos="below", gap=1.0)
    crooked(c, (0.16, 0.42), (0.6, 0.42), amp=0.07)
    lines(c, (0.72, 0.42), r"a free molecule\\in the same time", pos="right", align="left", color=WATER, gap=0)
    c.rounded_rect(0.04, 0.18, 2.0, 0.66, 0.06, color="muted", width=0.7)
