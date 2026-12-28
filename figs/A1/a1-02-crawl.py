"""A1, Chapter 2, fig:a1-02-crawl (section 4). A stretch of an earthworm as a bag of fluid with two sets of muscles. The volume stays the same:
length x diameter squared is 1 at rest, 1.5 x 0.816^2 = 1.00 and 0.7 x 1.195^2 = 1.00."""

import numpy as np

from _a1_02 import GREY, say, w
from bhb.figlib import figure

PANELS = 3
W, H = w(1), 3.35
LONG, WIDE, N = 1.9, 0.50, 6


def stretch(c, times, rings=False, bands=False):
    """The piece `times` as long as at rest, with its muscles; the shortened ones are in the accent."""
    a, b = LONG * times / 2, WIDE / times**0.5 / 2
    c.rounded_rect(-a, -b, a, b, 0.07, fill="white", color="ink", width=0.8)
    for u in np.linspace(-a, a, N + 1)[1:-1]:
        c.segment((u, -b), (u, b), color="muted", width=0.5)
    for sg in (1, -1):
        c.segment((-a + 0.05, sg * (b - 0.055)), (a - 0.05, sg * (b - 0.055)), color="accent" if bands else GREY, width=4.2 if bands else 2.6)
    d = 2 * a / N
    for k in range(N):
        u = -a + d * (k + 0.5)
        c.segment((u, -b - 0.015), (u, b + 0.015), color="accent" if rings else GREY, width=4.2 if rings else 2.6)
    return a, b


@figure("a1-02-crawl", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="Three panels, each a side view of the same piece of a worm with six rings. Panel a: at rest, with grey ring muscles across and grey lengthwise "
            "muscles along the wall. Panel b: the ring muscles are thick and coloured, and the piece is one and a half times as long and thinner. "
            "Panel c: the lengthwise muscles are thick and coloured, and the piece is shorter and thicker than at rest.")
def crawl(a, b, d):
    for c in (a, b, d):
        c.view(-2.6, 2.6, -0.36, 0.36)
    u, v = stretch(a, 1.0)
    a.path([(0.80, 0.24), (1.18, 0.24)], color="ink", width=0.6)
    say(a, 1.20, 0.24, "ring muscle", pos="right")
    a.path([(0.90, -v + 0.055), (1.18, -0.20)], color="ink", width=0.6)
    say(a, 1.20, -0.20, "lengthwise muscle", pos="right")
    say(a, -1.22, 0.0, "fluid inside", pos="left")
    a.path([(-1.20, 0.0), (-0.73, 0.0)], color="ink", width=0.6)
    a.caption = "at rest"
    stretch(b, 1.5, rings=True)
    b.caption = "ring muscles shorten: thin and long"
    stretch(d, 0.7, bands=True)
    d.caption = "lengthwise muscles shorten: thick and short"
