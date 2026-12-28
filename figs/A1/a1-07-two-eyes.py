"""A1, Chapter 7, fig:a1-07-two-eyes (07). The eye of an octopus and the eye of a vertebrate, with a piece of each retina."""

import math

import numpy as np

from _a1_07 import CODE, GREY, PALE, SHADE, head, lead, line, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.35


def ring(x, y, r, a0, a1, n=80):
    a = np.radians(np.linspace(a0, a1, n))
    return np.stack([x + r * np.cos(a), y + r * np.sin(a)], axis=1)


def eye(c, x, y, r, inverted):
    """Light comes from the left. The light cells are red, their nerve fibres black."""
    c.circle((x, y), r, fill="white", color="ink", width=1.4)
    c.polygon(np.vstack([ring(x, y, r * 0.97, -120, 120), ring(x, y, r * 0.80, 120, -120)]), fill=SHADE, color="accent", width=0.8)
    if inverted:
        gap = 5
        for s in (-1, 1):
            c.path(ring(x, y, r * 0.75, s * 112, s * gap, 40), color="ink", width=1.3)
        c.polygon(np.vstack([ring(x, y, r * 1.02, -gap, gap, 8), ring(x, y, r * 0.74, gap, -gap, 8)]), fill="white", color=None)
        for u in (-0.05, 0.0, 0.05):
            c.path([(x + r * 0.76, y + u), (x + r * 1.42, y + u * 0.7)], color="ink", width=1.4)
    else:
        for a in np.linspace(-62, 62, 11):
            p = (x + r * 0.98 * math.cos(math.radians(a)), y + r * 0.98 * math.sin(math.radians(a)))
            c.spline([p, (x + r * 1.16, y + r * 0.72 * math.sin(math.radians(a))), (x + r * 1.36, y + r * 0.35 * math.sin(math.radians(a)))], color="ink", width=0.9)
        c.polygon(oval(x + r * 1.50, y, r * 0.18, r * 0.44), fill=GREY, color="ink", width=0.6)
    lx = x - r * 0.62
    lens = r * 0.30
    c.polygon(oval(lx, y, lens if not inverted else lens * 0.62, lens if not inverted else lens * 1.12), fill=PALE, color="ink", width=1.0)
    for s in (-1, 1):
        c.path([(x - r * 0.78, y + s * r * 0.62), (x - r * 0.86, y + s * r * 0.26)], color="ink", width=2.4)


def cells(c, x, y, inverted):
    """Five light cells in a row; light comes from the left."""
    for k in range(5):
        yy = y + 0.36 - 0.18 * k
        if inverted:
            c.segment((x - 0.10, yy), (x + 0.42, yy), color="accent", width=5.0)
            c.circle((x - 0.17, yy), 0.055, fill=SHADE, color="ink", width=0.8)
            c.circle((x - 0.42, yy), 0.045, fill=GREY, color="ink", width=0.5)
            c.segment((x - 0.22, yy), (x - 0.38, yy), color="ink", width=0.9)
            c.path([(x - 0.46, yy), (x - 0.58, yy)], color="ink", width=0.9)
        else:
            c.segment((x - 0.42, yy), (x + 0.10, yy), color="accent", width=5.0)
            c.circle((x + 0.17, yy), 0.055, fill=SHADE, color="ink", width=0.8)
            c.path([(x + 0.225, yy), (x + 0.56, yy)], color="ink", width=0.9)
    if inverted:
        c.path([(x - 0.58, y + 0.40), (x - 0.58, y - 0.52)], color="ink", width=1.8)


@figure("a1-07-two-eyes", size=(W, H), aspect="equal",
        alt="Two round eyes side by side with light from the left: the eye of an octopus and the eye of a vertebrate. Each has an iris, a lens and a layer of light cells at the back. In the "
            "octopus the nerve fibres leave behind the layer, all round. In the vertebrate they run in front of the layer and leave together through a gap. Below, a piece of each layer: "
            "in the octopus the red ends of the cells point to the light and the fibres leave at the far side; in the vertebrate the red ends point away from the light and the "
            "fibres lie on the side of the light.")
def eyes(c):
    c.view(0, W, 0, H)
    for x, name, inv in ((1.32, "octopus", False), (4.00, "vertebrate", True)):
        head(c, x, H - 0.13, name)
        eye(c, x, 2.34, 0.62, inv)
        cells(c, x + 0.05, 0.80, inv)
        c.arrow((x - 1.24, 2.34), (x - 0.86, 2.34), width=1.8)
        c.arrow((x - 1.10, 0.80), (x - 0.72, 0.80), width=1.8)
        say(c, x - 1.03, 2.50, "light")
        say(c, x - 0.91, 0.96, "light")
        c.segment((x + 0.44, 1.84), (x + 0.30, 1.32), color="muted", width=0.8, dash="dashed")
    say(c, 1.37, 0.16, "nerve fibres behind")
    say(c, 4.05, 0.16, "nerve fibres in front")
    say(c, 2.66, 1.55, "lens")
    c.segment((2.50, 1.69), (1.02, 2.24), color="ink", width=0.5)
    c.segment((2.82, 1.69), (3.60, 2.20), color="ink", width=0.5)
    c.circle((1.02, 2.24), 0.016, fill="ink", color=None)
    c.circle((3.60, 2.20), 0.016, fill="ink", color=None)
    c.segment((2.66, 0.1), (2.66, 1.40), color="muted", width=0.7)
