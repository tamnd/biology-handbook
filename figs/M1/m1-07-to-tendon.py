"""M1, Chapter 7, fig:m1-07-to-tendon (section 3). From three chains in the cell to tied rods outside it, in four steps."""

import math

import numpy as np

from _m1_07 import SHADES, ball, inch, lead, rod, rope, say, tint, tubes, wavy
from bhb.figlib import figure

PANELS = 4
W, H = 5.29, 3.5
PW, PH = 2.54, 1.30
CUT = tint("protein", 0.35)


def ends(c, x0, x1, y):
    """The bulky pieces at the two ends of a rod."""
    ball(c, x0 - 0.05, y, 0.085, tint("muted", 0.55), "ink")
    ball(c, x1 + 0.07, y, 0.115, tint("muted", 0.55), "ink")


def scissors(c, x, y, s, angle):
    """An open pair of scissors with its cutting point at (x, y)."""
    t = math.radians(angle)
    r = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])

    def put(*pts):
        return [np.array([x, y]) + s * r @ np.array(p) for p in pts]

    for m in (1, -1):
        c.path(put((0.10, 0.30 * m), (-0.62, -0.20 * m)), color="accent", width=2.0)
        c.circle(put((-0.80, -0.32 * m))[0], 0.20 * s, color="accent", width=1.5)


@figure("m1-07-to-tendon", size=(W, H), aspect="equal", panels=PANELS, cols=2, share=False,
        alt="Four panels. Panel a: inside the cell three chains with round pieces at the right ends wind into a rope from the right. Panel b: outside the cell membrane, "
            "three rods with round pieces at both ends lie apart. Panel c: scissors have cut the round pieces off, and the bare rods lie side by side, shifted. Panel d: "
            "the same shifted rods with short thick links between neighbours.")
def to_tendon(a, b, d, e):
    for c in (a, b, d, e):
        inch(c, PW, PH)
    # (a) the rope winds up from the C ends
    a.caption = "the rope winds up"
    x = 1.18
    loose = []
    for k, y in enumerate((0.36, 0.0, -0.36)):
        p = wavy(0.24, x, 0, 0.045, 2.5, k)
        p[:, 1] += 0.62 + y * (1 - ((p[:, 0] - 0.24) / (x - 0.24)) ** 2) + 0.055 * math.cos(math.radians(90 + 120 * k)) * ((p[:, 0] - 0.24) / (x - 0.24)) ** 8
        loose.append(np.column_stack([p, np.zeros(len(p))]))
    tubes(a, loose, [tint("protein", k) for k in SHADES], 3.0, 0.6, cut=8)
    for p in loose:
        ball(a, 0.19, p[0, 1], 0.075, tint("muted", 0.55), "ink")
    rope(a, x, 2.10, 0.62, 0.055, 0.46, 1, width=3.0)
    for k in range(3):
        ball(a, 2.17 + (0.09 if k == 1 else 0), 0.62 + 0.12 * (1 - k), 0.095, tint("muted", 0.55), "ink")
    a.arrow((1.98, 0.30), (1.36, 0.30), color="accent", width=1.8)
    say(a, 2.20, 0.95, "C ends")
    say(a, 0.42, 1.18, "N ends")
    # (b) outside, kept apart
    b.caption = "outside, kept apart"
    s = np.linspace(0, PH, 60)
    for q in (0.10, 0.19):
        b.path(np.stack([q + 0.02 * np.sin(5 * s), s], axis=1), color="membrane", width=1.8)
    for x, y in ((0.55, 1.05), (0.98, 0.63), (0.50, 0.21)):
        rod(b, x, x + 1.12, y)
        ends(b, x, x + 1.12, y)
    # (c) the ends are cut off
    d.caption = "the end pieces are cut off"
    low = [(0.62, 0.49), (0.86, 0.35), (1.10, 0.21)]
    for x, y in low:
        rod(d, x, x + 1.12, y)
    rod(d, 0.62, 1.74, 1.02)
    ball(d, 0.42, 1.02, 0.085, tint("muted", 0.55), "ink")
    ball(d, 2.24, 1.02, 0.115, tint("muted", 0.55), "ink")
    scissors(d, 1.91, 1.02, 0.36, 90)
    # (d) links tie rod to rod
    e.caption = "links tie rod to rod"
    row = [(0.26, 1.00), (0.50, 0.80), (0.74, 0.60), (0.98, 0.40)]
    for x, y in row:
        rod(e, x, x + 1.12, y)
    for (x, y), (_, y2) in zip(row, row[1:], strict=False):
        for q in (x + 0.34, x + 0.92):
            e.path([(q, y - 0.045), (q, y2 + 0.045)], color="accent", width=4.0)
    say(e, 2.20, 1.08, "link")
    lead(e, (1.93, 1.05), (1.24, 0.91))
