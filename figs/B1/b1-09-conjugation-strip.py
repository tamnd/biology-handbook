"""B1, Chapter 9, fig:b1-09-conjugation-strip (section 5). The F plasmid passes from a cell to its neighbour."""

import numpy as np

from _b1_09 import cell, lead, loop, ring, say, w
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:b1-09-conjugation
W, H = w(1), 3.2
VX, VY = 1.30, 0.56
CW, CH = 0.98, 0.62
R = 0.125


def chrom(c, x, y):
    loop(c, ring(x, y, 0.22, 0.17, lobes=8), width=0.9)


def strands(c, x, y, both=True, gap=None):
    c.circle((x, y), R, color="accent", width=1.7)
    if both:
        c.circle((x, y), R - 0.045, color="accent", width=1.7)


def pili(c, x, m, skip=None):
    for k, (u, v, l, g) in enumerate(((0.10, CH / 2, 0.22, 75), (-0.25, -CH / 2, 0.20, -110))):
        a = np.radians(g)
        c.spline([(x + u, v - 0.02), (x + u + 0.5 * l * np.cos(a) + 0.02, v + 0.5 * l * np.sin(a)), (x + u + l * np.cos(a), v + l * np.sin(a))], color="ink", width=0.8)


@figure("b1-09-conjugation-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels with two rod-shaped cells side by side. Each cell has a blue loop of DNA. Panel a: the left cell also has a small ring of two red strands, the F "
            "plasmid, and a thin thread from it touches the right cell. Panel b: the cells lie against each other, and one strand of the ring is cut. Panel c: the cut strand "
            "runs from the left cell into the right cell. Panel d: both cells have a ring of two red strands, and both have thin threads on their surface.")
def strip(a, b, d, e):
    far, near = 0.76, 0.50
    for c in (a, b, d, e):
        c.view(-VX, VX, -VY, VY)
    # a
    a.spline([(-far + CW / 2 - 0.03, 0.02), (-0.12, 0.06), (0.10, -0.03), (far - CW / 2 + 0.01, 0.0)], color="ink", width=1.4)
    for m in (-1, 1):
        cell(a, m * far, 0, CW, CH)
        chrom(a, m * far - 0.17, 0)
    strands(a, -far + 0.26, 0)
    pili(a, -far, 1)
    say(a, 0.0, 0.25, "pilus")
    lead(a, (0, 0.17), (0, 0.06))
    a.caption = "a thread touches"
    # b
    for m in (-1, 1):
        cell(b, m * near, 0, CW, CH)
        chrom(b, m * near - (0.17 if m < 0 else -0.17), 0)
    x = -near + 0.26
    b.circle((x, 0), R - 0.045, color="accent", width=1.7)
    t = np.radians(np.linspace(35, 375, 60))
    b.path(np.stack([x + R * np.cos(t), R * np.sin(t)], axis=1), color="accent", width=1.7)
    say(b, 0.62, 0.45, "one strand is cut")
    lead(b, (0.10, 0.45), (-0.02, 0.45), (x + 0.12, 0.09))
    b.caption = "the cells come close"
    # c
    for m in (-1, 1):
        cell(d, m * near, 0, CW, CH)
        chrom(d, m * near - (0.17 if m < 0 else -0.17), 0)
    d.circle((x, 0), R - 0.045, color="accent", width=1.7)
    t = np.radians(np.linspace(80, 330, 40))
    arc = np.stack([x + R * np.cos(t), R * np.sin(t)], axis=1)
    d.path(arc, color="accent", width=1.7)
    d.spline([tuple(arc[0]), (x + 0.12, R + 0.01), (0.0, 0.10), (0.16, 0.11), (0.28, 0.03), (0.22, -0.08), (0.12, -0.05)], color="accent", width=1.7, arrow="->")
    d.caption = "one strand passes over"
    # d
    for m in (-1, 1):
        cell(e, m * (far - 0.04), 0, CW, CH)
        chrom(e, m * (far - 0.04) - 0.17, 0)
        strands(e, m * (far - 0.04) + 0.26, 0)
        pili(e, m * (far - 0.04), 1)
    e.caption = "both cells have the plasmid"
