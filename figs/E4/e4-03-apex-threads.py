"""E4, Chapter 3, fig:e4-03-apex-threads (05-threads-in-the-apex-chert.md). One thread and its two readings, drawn after the
descriptions of Schopf and co-workers (2018) and Brasier and co-workers (2015). Our own drawing."""

import numpy as np

from _e4_03 import CODE, SEA_PALE, STONE_PALE, cell_thread, curve, lead, mineral_thread, rect, say, scale_bar, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = 1.7, 1.95


@figure("e4-03-apex-threads", size=(w(1), 2.35), panels=3,
        alt="Three drawings. A bent dark thread with darker bars in grey rock, with a bar of 10 micrometres. A chain of cells, each with a closed dark wall. A stack of plates of uneven"
            " width, with dark carbon between them and outside.")
def threads(a, b, d):
    for c in (a, b, d):
        c.view(0, W, 0, H)
        c.polygon(rect(0.03, 0.42, W - 0.03, H - 0.02), fill=tint("muted", 0.88), color="muted", width=0.6)
    r = np.random.RandomState(7)
    line = curve([(0.3, 0.72), (0.5, 0.98), (0.82, 1.1), (1.05, 1.32), (1.3, 1.72)], n=20)
    a.polygon(sh.tube(line, 0.075), fill=tint("ink", 0.45), color="ink", width=0.8)
    n = sh.normals(line)
    for k in range(4, len(line) - 3, 6):
        a.segment(line[k] - n[k] * 0.066, line[k] + n[k] * 0.066, color="ink", width=1.8)
    a.stipple([(r.uniform(0.08, W - 0.08), r.uniform(0.47, H - 0.07)) for _ in range(70)], 0.014, color="muted")
    # the thread is about 5 micrometres wide, the bar shows 10
    scale_bar(a, 0.1, 0.22, 0.3, "10 µm")
    a.caption = "one view"
    cell_thread(b, W / 2, 1.2, 1.42, 0.2, cells=6)
    lead(b, (0.72, 0.4), (0.85, 0.98))
    say(b, W / 2, 0.24, "closed wall")
    b.caption = "cells"
    mineral_thread(d, W / 2, 1.2, 1.42, 0.24, plates=8, seed=11)
    lead(d, (0.72, 0.4), (0.76, 1.0))
    say(d, W / 2, 0.24, "mineral plate")
    d.caption = "plates"
