"""F12, Chapter 16, fig:f12-16-opening-plate (index.md). The kitchen table with a food, a pill and a gadget."""

import numpy as np

from _f12_16 import DARK, FAINT, GREY, PALE, PENS, SOFT, bracelet, chocolate, clock, closed, crumb, cup, head, jar, oval, pen, w
from bhb.figlib import figure

W, H = w(1), 3.40


def flat(x0, x1, y0, x2, x3, y1):
    """A map of the unit square to a sheet that lies on the table: front edge x0 to x1 at y0, back edge x2 to x3 at y1."""
    return lambda u, v: ((x0 + (x1 - x0) * u) * (1 - v) + (x2 + (x3 - x2) * u) * v, y0 + (y1 - y0) * v)


def window(c):
    x0, x1, y0, y1 = 0.62, 2.02, 2.06, 3.20
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=1.8)
    c.polygon(closed((x0 + 0.02, y0 + 0.02), (x0 + 0.02, y0 + 0.24), (0.98, y0 + 0.36), (1.40, y0 + 0.22), (1.78, y0 + 0.32), (x1 - 0.02, y0 + 0.26), (x1 - 0.02, y0 + 0.02), n=1), fill=PALE, color="ink", width=0.7)
    c.segment((1.66, y0 + 0.30), (1.66, y0 + 0.52), color="ink", width=1.8)
    c.polygon(closed((1.44, y0 + 0.56), (1.50, y0 + 0.78), (1.66, y0 + 0.88), (1.82, y0 + 0.78), (1.88, y0 + 0.56), (1.66, y0 + 0.48)), fill=SOFT, color="ink", width=0.8)
    c.segment(((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), color="ink", width=1.3)
    c.segment((x0, 2.72), (x1, 2.72), color="ink", width=1.3)
    c.segment((x0 - 0.08, y0 - 0.02), (x1 + 0.08, y0 - 0.02), color="ink", width=3.0)


def newspaper(c):
    P = flat(0.34, 2.10, 0.50, 0.56, 2.02, 1.62)
    c.polygon([P(0.02, -0.03), P(1.02, -0.03), P(1.02, 0.97), P(0.02, 0.97)], fill=SOFT, color="ink", width=0.8)
    c.polygon([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], fill="white", color="ink", width=1.1)
    c.path([P(0.06, 0.93), P(0.94, 0.93)], color="ink", width=1.8)
    c.path([P(0.06, 0.88), P(0.94, 0.88)], color="ink", width=0.6)
    head(c, *P(0.5, 0.745), "Chocolate is good")
    head(c, *P(0.5, 0.575), "for the heart")
    for a, b in ((0.06, 0.34), (0.39, 0.64), (0.69, 0.94)):
        for v in np.linspace(0.42, 0.07, 6):
            c.path([P(a, v), P(b, v)], color="muted", width=0.8)


def glass(c, x, y):
    tops = [(-0.33, 0.98), (-0.22, 1.12), (-0.11, 1.05), (0.00, 1.18), (0.11, 1.07), (0.21, 1.13), (0.34, 0.99)]
    c.polygon([(x - 0.20, y + 0.62), (x + 0.20, y + 0.62), (x + 0.16, y), (x - 0.16, y)], fill="white", color=None)
    for k, (dx, dy) in enumerate(tops):
        pen(c, x + dx, y + dy, x + 0.33 * dx + (0.02 if k % 2 else -0.02), y + 0.05, PENS[k], 0.062)
    c.polygon([(x - 0.20, y + 0.62), (x + 0.20, y + 0.62), (x + 0.16, y), (x - 0.16, y)], fill="white", color=None, opacity=0.55)
    c.path([(x - 0.20, y + 0.62), (x - 0.16, y + 0.01), (x - 0.10, y - 0.015), (x + 0.10, y - 0.015), (x + 0.16, y + 0.01), (x + 0.20, y + 0.62)], color="ink", width=1.1)
    c.polygon(oval(x, y + 0.62, 0.20, 0.035), color="ink", width=0.9)


@figure("f12-16-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a kitchen table from the front. On it lie a newspaper with the headline Chocolate is good for the heart, a bar of chocolate with a corner broken off, a jar of "
            "tablets with a ginkgo leaf on the label, and an open copper bracelet. A glass holds seven pens. Behind the table are a window and a wall clock.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=FAINT, color=None)
    window(c)
    clock(c, 3.16, 2.80, 0.29, 7, 20, 1.1)
    # the table: its top, its front edge and two legs
    c.polygon([(0.03, 0.30), (W - 0.03, 0.30), (W - 0.36, 1.84), (0.36, 1.84)], fill="white", color="ink", width=1.2)
    c.polygon([(0.03, 0.18), (W - 0.03, 0.18), (W - 0.03, 0.30), (0.03, 0.30)], fill=SOFT, color="ink", width=1.0)
    for x in (0.22, W - 0.40):
        c.polygon([(x, 0.03), (x + 0.18, 0.03), (x + 0.18, 0.18), (x, 0.18)], fill=GREY, color="ink", width=0.8)
    newspaper(c)
    jar(c, 2.70, 1.20, 0.86)
    c.polygon(oval(3.20, 1.22, 0.055, 0.032), fill="white", color="ink", width=0.9)
    c.polygon(oval(3.32, 1.32, 0.055, 0.032), fill="white", color="ink", width=0.9)
    chocolate(c, flat(2.40, 3.62, 0.48, 2.50, 3.58, 0.98))
    crumb(c, flat(3.72, 3.86, 0.80, 3.73, 3.86, 0.90))
    bracelet(c, 4.44, 0.74, 0.74)
    glass(c, 4.36, 1.24)
    cup(c, 3.70, 1.44, 1.35)
    c.polygon([(0.03, 0.03), (W - 0.03, 0.03), (W - 0.03, H - 0.03), (0.03, H - 0.03)], fill=None, color=DARK, width=1.2)
