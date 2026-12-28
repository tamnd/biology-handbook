"""F12, Chapter 11, fig:f12-11-light-strip (section 3). How a day of light sets the clock, in four steps."""

import numpy as np

from _f12_11 import FAINT, NIGHT, PALE, RED, brain, clock, face, line, moon, put, sun, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.55
SPOT = (0.0, 0.235)


def base(c, dark, shift):
    """The head with its brain, its nerve and its clock. The clock shows the hour of the body: 7 by day, 9 in the evening."""
    c.view(-1.27, 1.27, -0.68, 0.68)
    c.polygon([(-1.24, -0.66), (1.24, -0.66), (1.24, 0.66), (-1.24, 0.66)], fill=NIGHT if dark else "white", color="muted", width=0.7)
    q = put(0.34, 0.02, 1.12)
    face(c, q)
    brain(c, q)
    line(c, *q([(-0.25, 0.04), (-0.17, 0.0), (-0.08, 0.02), (-0.03, 0.095)]), color="accent", width=1.3)
    x, y = q([SPOT])[0]
    return q, x, y


def dial(c, x, y, hour, minute, old=None):
    clock(c, x, y, 0.155, hour, minute, 0.75)
    if old is not None:
        a = np.radians(np.linspace(old[0], old[1], 24))
        p = np.stack([x + 0.215 * np.sin(a), y + 0.215 * np.cos(a)], axis=1)
        c.path(p[:-3], color="accent", width=1.6)
        c.arrow(p[-5], p[-1], color="accent", width=1.6)


def gland(c, q, dots):
    x, y = q([(0.185, 0.085)])[0]
    c.polygon(q([(0.155, 0.10), (0.215, 0.10), (0.20, 0.03), (0.17, 0.03)]), fill=RED if dots else "white", color="ink", width=0.8)
    if dots:
        for u, v in ((0.27, 0.13), (0.24, 0.20), (0.31, 0.21), (0.20, 0.27), (0.28, 0.29), (0.18, 0.36), (0.25, 0.36), (0.20, 0.16), (0.34, 0.05), (0.13, -0.08), (0.10, -0.20), (0.18, -0.24),
                     (0.02, -0.33), (0.14, -0.40), (0.05, -0.47), (0.20, -0.50)):
            c.circle(tuple(q([(u, v)])[0]), 0.020, fill="accent", color=None)
    return x, y


def window(c, x0, y0, x1, y1, sky="white"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=sky, color="ink", width=1.4)


def rays(c, q, x0, up):
    """Three beams side by side that fall on the eye."""
    ex, ey = q([(-0.44, 0.05)])[0]
    for d in (-0.075, 0.0, 0.075):
        c.arrow((x0, ey + up + d), (ex - 0.02, ey + d), color="accent", width=1.1)


@figure("f12-11-light-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four drawings of a head from the side, with an eye, a brain and a small clock in the brain. Panel a: the sun shines into the eye, and an arrow runs from the "
            "eye to the clock. Panel b: the hand of the clock is turned back a little. Panel c: a moon in the window, and dots of melatonin come from a small gland. Panel "
            "d: a lamp shines into the eye at night, there are no dots yet, and the hand of the clock is turned forward.")
def strip(a, b, d, e):
    q, x, y = base(a, False, 0)
    sun(a, -0.93, 0.30, 0.13)
    rays(a, q, -0.68, 0.17)
    dial(a, x, y, 7, 0)
    gland(a, q, False)
    a.arrow(tuple(q([(-0.10, 0.005)])[0]), tuple(q([(-0.025, 0.10)])[0]), color="accent", width=1.6)
    a.caption = "morning light comes in"
    q, x, y = base(b, False, 0)
    sun(b, -0.93, 0.30, 0.13)
    dial(b, x, y, 6, 45, old=(60, -50))
    gland(b, q, False)
    b.caption = "the clock is set earlier"
    q, x, y = base(d, True, 0)
    window(d, -1.14, -0.10, -0.62, 0.52, sky=FAINT)
    moon(d, -0.88, 0.22, 0.14)
    dial(d, x, y, 9, 0)
    gland(d, q, True)
    d.caption = "in the dark: melatonin"
    q, x, y = base(e, True, 0)
    # a lamp on a stand
    e.segment((-0.93, -0.56), (-0.93, 0.12), color="ink", width=1.6)
    e.segment((-1.06, -0.56), (-0.80, -0.56), color="ink", width=2.0)
    e.polygon([(-1.12, 0.10), (-0.74, 0.10), (-0.83, 0.40), (-1.03, 0.40)], fill=RED, color="ink", width=1.0)
    rays(e, q, -0.66, 0.10)
    dial(e, x, y, 9, 30, old=(-60, 50))
    gland(e, q, False)
    e.caption = "bright light at night: later"
