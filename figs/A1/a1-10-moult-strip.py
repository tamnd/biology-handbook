"""A1, Chapter 10, fig:a1-10-moult-strip (section 3). One moult of a woodlouse in six steps. The coloured part is the new skin while it is soft."""

import numpy as np

from _a1_10 import GREY, line, say, w, woodlouse
from bhb.figlib import figure, tint

PANELS = 6
W, H = w(1), 3.55
VW, VH = 1.66, 1.28


def shed(c, x, y, s, half, angle):
    woodlouse(c, x, y, s, front="white" if half == "front" else None, back="white" if half == "back" else None, edge="ink", width=0.5, limb="muted", angle=angle)


def swell(c, x, y, s, u0, u1):
    for u in np.linspace(u0, u1, 3):
        for m in (1, -1):
            c.arrow((x + u * s, y + m * 0.31 * s), (x + u * s, y + m * 0.44 * s), color="ink", width=1.2)


@figure("a1-10-moult-strip", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Six panels. Panel a: a cut through the skin, with a hard old layer on top, a gap, a thin folded new skin in colour, and a row of cells. Panel b: a woodlouse from above; "
            "its back half is in colour, and the empty white back skin lies behind it. Panel c: arrows show that the back half swells and is now wider than the front. Panel d: the back is "
            "grey again, the front half is in colour, and the empty front skin lies in front. Panel e: arrows show that the front half swells. Panel f: the whole animal is grey and larger than before.")
def moult(a, b, d, e, f, g):
    for c in (a, b, d, e, f, g):
        c.view(0, VW, 0, VH)
    y = 0.62
    # a: the wall
    a.polygon([(0.05, 0.74), (1.61, 0.74), (1.61, 0.94), (0.05, 0.94)], fill=tint("ink", 0.35), color="ink", width=0.6)
    for k in range(9):
        x = 0.05 + k * 1.56 / 9
        a.polygon([(x, 0.22), (x + 1.56 / 9, 0.22), (x + 1.56 / 9, 0.40), (x, 0.40)], fill="white", color="ink", width=0.6)
        a.circle((x + 0.087, 0.31), 0.032, fill=GREY, color=None)
    xs = np.linspace(0.05, 1.61, 120)
    line(a, *[(u, 0.50 + 0.055 * np.sin(2 * np.pi * (u - 0.05) / 0.13)) for u in xs], color="accent", width=2.4)
    say(a, 0.83, 1.10, "old skin")
    say(a, 0.83, 0.10, "skin cells")
    a.caption = "new skin below"
    # b: the back half comes off
    woodlouse(b, 1.09, y, 0.82, front=GREY, back="accent")
    shed(b, 0.42, y, 0.72, "back", 0)
    b.caption = "back half off"
    # c: the back half swells
    woodlouse(d, 0.76, y, 0.94, front=None, back="accent")
    woodlouse(d, 0.77, y, 0.82, front=GREY, back=None)
    swell(d, 0.76, y, 0.94, -0.32, -0.08)
    d.caption = "back half swells"
    # d: the front half comes off
    woodlouse(e, 0.52, y, 0.94, front=None, back=GREY)
    woodlouse(e, 0.53, y, 0.82, front="accent", back=None)
    shed(e, 1.14, y, 0.72, "front", 0)
    e.caption = "front half off"
    # e: the front half swells
    woodlouse(f, 0.76, y, 0.94, front="accent", back=GREY)
    swell(f, 0.76, y, 0.94, 0.04, 0.26)
    f.caption = "front half swells"
    woodlouse(g, 0.76, y, 0.94, front=GREY, back=GREY)
    g.caption = "all hard again"
