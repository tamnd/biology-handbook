"""B1, Chapter 1, fig:b1-01-fluorescence-path (section 4). The way of the light in a fluorescence microscope, and what one glowing molecule does."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, PALE, SHADE, lead, oval, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3
SHORT, LONG = 0.105, 0.185          # the two wavelengths of the drawing, in inches


def wavy(c, p, q, lam, color, width=1.3, amp=0.035):
    """A wave from p to q with an arrow head."""
    p, q = np.array(p, float), np.array(q, float)
    long = np.hypot(*(q - p))
    d = (q - p) / long
    n = np.array([-d[1], d[0]])
    s = np.linspace(0, long - 0.10, 260)
    pts = p + s[:, None] * d + (amp * np.sin(2 * math.pi * s / lam) * np.clip((long - 0.10 - s) / 0.06, 0, 1))[:, None] * n
    c.path(pts, color=color, width=width)
    c.arrow(tuple(q - 0.12 * d), tuple(q), color=color, width=width)


@figure("b1-01-fluorescence-path", size=(W, H), aspect="equal", panels=2, ratios=(1.55, 1), share=False,
        alt="Two drawings. Drawing a: a lamp on the left sends short waves through a filter to a tilted mirror. The mirror sends them down through a lens onto cells on a glass "
            "slide. Longer red waves come back up from the cells through the lens, pass the mirror and a second filter, and reach an eye at the top. Drawing b: a barrel-shaped "
            "molecule takes in a short wave from the left and gives off a longer red wave to the right.")
def path(a, b):
    a.view(-1.75, 1.35, -1.40, 1.55)
    x = 0.25
    # lamp and first filter
    a.circle((-1.42, 0.10), 0.17, fill="white", color="ink", width=1.0)
    for g in range(0, 360, 45):
        d = np.array([math.cos(math.radians(g)), math.sin(math.radians(g))])
        a.path([(-1.42, 0.10) + 0.21 * d, (-1.42, 0.10) + 0.28 * d], color="ink", width=0.9)
    a.polygon([(-0.80, -0.16), (-0.72, -0.16), (-0.72, 0.36), (-0.80, 0.36)], fill=GREY, color="ink", width=0.7)
    # mirror
    m = np.array([(-0.27, 0.27), (0.27, -0.27)])
    c0 = np.array([x, 0.10])
    a.polygon([c0 + m[0] + (-0.03, -0.03), c0 + m[1] + (-0.03, -0.03), c0 + m[1] + (0.03, 0.03), c0 + m[0] + (0.03, 0.03)], fill=PALE, color="ink", width=0.8)
    # objective and slide
    a.polygon(oval(x, -0.62, 0.34, 0.09, n=120), fill=FAINT, color="ink", width=0.9)
    a.polygon([(x - 0.75, -1.27), (x + 0.75, -1.27), (x + 0.75, -1.19), (x - 0.75, -1.19)], fill=PALE, color="ink", width=0.7)
    for dx, g in ((-0.30, 10), (0.0, -20), (0.32, 35)):
        a.polygon(rod(x + dx, -1.11, 0.20, 0.08, g), fill=SHADE, color="accent", width=0.8)
    # second filter and eye
    a.polygon([(x - 0.27, 0.68), (x + 0.27, 0.68), (x + 0.27, 0.76), (x - 0.27, 0.76)], fill=GREY, color="ink", width=0.7)
    a.spline([(x - 0.28, 1.36), (x, 1.22), (x + 0.28, 1.36)], color="ink", width=1.2)
    a.spline([(x - 0.28, 1.36), (x, 1.49), (x + 0.28, 1.36)], color="ink", width=1.2)
    a.circle((x, 1.355), 0.062, fill="ink", color=None)
    # light
    wavy(a, (-1.10, 0.10), (-0.84, 0.10), SHORT, "ink")
    wavy(a, (-0.68, 0.10), (x - 0.09, 0.10), SHORT, "ink")
    wavy(a, (x - 0.09, -0.06), (x - 0.09, -0.50), SHORT, "ink")
    wavy(a, (x - 0.09, -0.72), (x - 0.09, -1.02), SHORT, "ink")
    wavy(a, (x + 0.11, -1.02), (x + 0.11, -0.72), LONG, "accent")
    wavy(a, (x + 0.11, -0.52), (x + 0.11, -0.10), LONG, "accent")
    wavy(a, (x + 0.11, 0.08), (x + 0.11, 0.64), LONG, "accent")
    wavy(a, (x + 0.11, 0.80), (x + 0.11, 1.16), LONG, "accent")
    say(a, -1.42, 0.55, "lamp")
    say(a, -0.76, 0.53, "filter 1")
    say(a, 0.92, 0.72, "filter 2")
    say(a, 0.92, -0.10, "mirror")
    say(a, 0.98, -0.62, "lens")
    say(a, -0.92, -1.23, "cells")
    a.caption = "the way of the light"

    b.view(-1.0, 1.0, -1.40, 1.55)
    y = 0.12
    b.polygon(rod(0, y, 0.95, 0.62, 90), fill=FAINT, color="ink", width=1.0)
    for dx in (-0.2, -0.07, 0.07, 0.2):
        b.spline([(dx - 0.05, y - 0.30), (dx + 0.03, y), (dx + 0.05, y + 0.30)], color="ink", width=0.7)
    b.circle((0, y), 0.085, fill="accent", color="ink", width=0.6)
    wavy(b, (-0.98, y + 0.25), (-0.36, y + 0.10), SHORT, "ink")
    wavy(b, (0.36, y + 0.10), (0.98, y + 0.25), LONG, "accent")
    say(b, -0.62, 0.72, "blue in")
    say(b, 0.62, 0.72, "green out")
    b.caption = "one glowing molecule"
