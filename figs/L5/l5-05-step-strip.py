"""L5, Chapter 5, fig:l5-05-step-strip (02-a-key-in-the-field.md). What to do at a step of a key that does not fit."""

import numpy as np

from _l5_05 import CODE, DARK, PALE, SHADE, bumblebee, put, say, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:l5-05-no-fit
FORK = [(0.10, 0.60), (0.36, 0.60)]
UP, DOWN = [(0.36, 0.60), (0.58, 0.92), (0.84, 0.92)], [(0.36, 0.60), (0.58, 0.28), (0.84, 0.28)]


def ends(p):
    for y in (0.92, 0.28):
        p.circle((0.88, y), 0.06, fill=PALE, color="ink", width=1.0)


def card(p, x0, y0, wide, high, kind, crossed=False):
    p.rounded_rect(x0, y0, x0 + wide, y0 + high, 0.03, color="ink", width=1.0, fill="white")
    bumblebee(p, put(x0 + wide * 0.30, y0 + high * 0.5, high * 0.72), kind, 0.5, wings=False)
    for k in range(3):
        y = y0 + high * (0.74 - 0.24 * k)
        p.segment((x0 + wide * 0.60, y), (x0 + wide * 0.92, y), color="muted", width=1.4)
        if crossed and k == 1:
            for m in (1, -1):
                p.segment((x0 + wide * 0.66, y - 0.07 * m), (x0 + wide * 0.86, y + 0.07 * m), color="accent", width=2.0)


@figure("l5-05-step-strip", size=(w(1), 1.75), panels=4,
        alt="Four panels. Panel 1, mark: a fork in a path with a question mark at it. Panel 2, walk both: both branches of the fork are drawn thick, each to its end. "
            "Panel 3, compare: two end cards beside a list, one mark on the first card is crossed. Panel 4, shared name: the two ends sit inside one ring with the word "
            "Bombus.")
def step_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0, 1, 0, 1.2)
    for p, wide in ((p1, 1.2), (p2, 3.2)):
        p.path(FORK, color="ink", width=3.2)
        for branch in (UP, DOWN):
            p.path(branch, color="accent" if wide > 2 else "ink", width=wide)
        ends(p)
        p.circle((0.36, 0.60), 0.12, fill="white", color="ink", width=1.2)
        say(p, 0.36, 0.60, r"\textbf{?}", color="accent")
    p1.caption = "mark"
    p2.caption = "walk both"
    card(p3, 0.02, 0.66, 0.56, 0.44, "pascuorum", crossed=True)
    card(p3, 0.02, 0.10, 0.56, 0.44, "terrestris")
    p3.rounded_rect(0.68, 0.18, 0.98, 1.02, 0.02, color="ink", width=1.0, fill=SHADE)
    for k in range(5):
        p3.segment((0.73, 0.90 - 0.15 * k), (0.93, 0.90 - 0.15 * k), color="ink", width=1.2)
    p3.caption = "compare"
    t = np.linspace(0, 2 * np.pi, 60)
    p4.polygon(np.stack([0.5 + 0.47 * np.cos(t), 0.60 + 0.55 * np.sin(t)], axis=1), fill="white", color="accent", width=2.0)
    bumblebee(p4, put(0.31, 0.74, 0.42), "terrestris", 0.6, wings=False)
    bumblebee(p4, put(0.69, 0.74, 0.42), "terrestris", 0.6, wings=False)
    say(p4, 0.50, 0.32, r"\textit{Bombus}")
    p4.caption = "shared name"
