"""C1, Chapter 7, fig:length-ladder (04-beads-fibres-and-chromosomes.md). The packing of the DNA thread in five steps,
each shorter and thicker than the last: the bare helix (2 nm), the helix wound on histone beads (beads on a string,
11 nm), the string coiled into a fibre (30 nm), the fibre thrown into loops on a scaffold, and the short fat rod of a
chromosome ready for division. One thread colour throughout. Each rung is drawn at its own zoom, not to scale between
rungs. A drawing of our own."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, HISTONE

CODE = "C1"
XS = (-11.0, -5.5, 0.0, 5.5, 11.0)


def helix(c, x):
    """Rung 1: the bare double helix."""
    y = np.linspace(-1.3, 1.3, 90)
    s = 0.28 * np.sin(y * 3.4)
    c.polyline(np.stack([x + s, y], axis=1), color=DNA, width=1.0)
    c.polyline(np.stack([x - s, y], axis=1), color=DNA, width=1.0)
    for yy in np.linspace(-1.1, 1.1, 9):
        ss = 0.28 * np.sin(yy * 3.4)
        c.segment((x - ss, yy), (x + ss, yy), color=DNA, width=0.6)


def beads(c, x):
    """Rung 2: beads on a string."""
    ys = np.linspace(-1.1, 1.1, 4)
    for i, yy in enumerate(ys):
        c.polygon(np.stack([x + 0.42 * np.cos(np.linspace(0, 2 * np.pi, 40)),
                            yy + 0.33 * np.sin(np.linspace(0, 2 * np.pi, 40))], axis=1),
                  fill=tint(HISTONE, 0.45), color=HISTONE, width=0.7)
        if i < len(ys) - 1:
            c.spline([(x, yy + 0.33), (x + 0.3, (yy + ys[i + 1]) / 2), (x, ys[i + 1] - 0.33)], color=DNA, width=0.9)
    c.segment((x, 1.3), (x, 1.44), color=DNA, width=0.9)


def fibre(c, x):
    """Rung 3: the string coiled into a thicker fibre."""
    for yy in np.linspace(-1.2, 1.2, 7):
        for dx in (-0.35, 0.35):
            c.polygon(np.stack([x + dx + 0.38 * np.cos(np.linspace(0, 2 * np.pi, 32)),
                                yy + 0.28 * np.sin(np.linspace(0, 2 * np.pi, 32))], axis=1),
                      fill=tint(HISTONE, 0.5), color=HISTONE, width=0.5)


def loops(c, x):
    """Rung 4: the fibre thrown into loops on a scaffold."""
    c.segment((x, -1.4), (x, 1.4), color=HISTONE, width=2.2)
    for yy in np.linspace(-1.15, 1.15, 5):
        for sx in (-1, 1):
            c.spline([(x, yy - 0.2), (x + sx * 0.95, yy), (x, yy + 0.2)], color=DNA, width=0.9)


def rod(c, x):
    """Rung 5: a short fat chromosome, pinched at the centromere."""
    for sy in (1, -1):
        c.rounded_rect(x - 0.55, sy * 0.15, x + 0.55, sy * 1.35, 0.4, fill=tint(DNA, 0.4), color=DNA, width=1.1)
    c.segment((x - 0.5, 0.0), (x + 0.5, 0.0), color="white", width=1.6)


@figure("c1-07-length-ladder", size=(4.9, 2.1),
        alt="Five rungs left to right, thin to thick, all in the one DNA-thread colour. The bare helix two nanometres "
            "wide, the helix wound on histone beads at eleven nanometres (beads on a string), the beads coiled into a "
            "thirty nanometre fibre, the fibre looped on a scaffold, and a short fat chromosome. Not to scale between "
            "rungs.")
def length_ladder(c):
    helix(c, XS[0])
    beads(c, XS[1])
    fibre(c, XS[2])
    loops(c, XS[3])
    rod(c, XS[4])
    titles = ("helix", "beads on a string", "fibre", "loops", "chromosome")
    widths = ("2 nm", "11 nm", "30 nm", "", "")
    for x, t, w in zip(XS, titles, widths):
        c.text((x, 1.9), t, pos="above", size="footnotesize")
        if w:
            c.text((x, -1.7), w, pos="below")
    c.label((0, -2.9), r"\itshape not to scale between rungs", pos="below", math=False, color="muted")
