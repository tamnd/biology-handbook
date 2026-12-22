"""C1, Chapter 7, fig:summary-nucleus (summary.md). One picture of the whole chapter: a cutaway nucleus walled by the
double envelope with pores, one pore enlarged to show it sorting small from large; inside, the packing from bare helix
through beads on a string to a folded chromosome; one region open and read, another packed and shut, with a small Barr
body at the edge. Banner: same book, read in part. Reuses the colours and signs of the chapter, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import CARRIER, DNA, HISTONE, READ, SHUT, SKIN
from _c1_07 import bead

CODE = "C1"
R = 3.0


def pore_on(c, deg, r=R):
    """A pore in the envelope at angle deg: a short gap with two neck blocks."""
    a = np.radians(deg)
    n = np.array([np.cos(a), np.sin(a)])
    t = np.array([-np.sin(a), np.cos(a)])
    for s in (-1, 1):
        p0 = (r - 0.25) * n + s * 0.32 * t
        p1 = (r + 0.1) * n + s * 0.32 * t
        c.segment(tuple(p0), tuple(p1), color=HISTONE, width=2.4)


def helix(c, x, y, h=0.9):
    yy = np.linspace(y - h, y + h, 40)
    s = 0.14 * np.sin(yy * 7)
    c.polyline(np.stack([x + s, yy], axis=1), color=DNA, width=1.0)
    c.polyline(np.stack([x - s, yy], axis=1), color=DNA, width=1.0)


@figure("c1-07-summary-nucleus", size=(4.5, 3.4),
        alt="A cutaway nucleus walled by the double envelope with pores. One pore is enlarged to show it letting a "
            "small ball through and a large ball only with a carrier. Inside, a strip runs from a bare helix through "
            "beads on a string to a folded chromosome. One region is open and marked read, another packed dark and "
            "marked shut, with a small Barr body at the edge. A banner reads same book, read in part.")
def summary_nucleus(c):
    # the banner
    c.rounded_rect(-3.4, 3.7, 3.4, 4.6, 0.25, fill=tint(READ, 0.78), color=READ, width=1.1)
    c.text((0, 4.15), "same book, read in part", pos="center", color=READ)

    # the double envelope with pores
    c.circle((0, 0), R, color=SKIN, width=2.2)
    c.circle((0, 0), R - 0.22, color=SKIN, width=1.4)
    for deg in (55, 125, 160, 215, 305):
        pore_on(c, deg)

    # the packing strip: bare helix -> beads on a string -> folded chromosome
    helix(c, -1.9, 1.1)
    for i in range(3):
        bead(c, (-0.9 + i * 0.5, 1.1), 0.22)
    for sy in (1, -1):
        c.rounded_rect(1.5, 1.1 + sy * 0.1, 2.0, 1.1 + sy * 0.95, 0.22, fill=tint(DNA, 0.4), color=DNA, width=0.9)
    c.segment((1.55, 1.1), (1.95, 1.1), color="white", width=1.2)
    c.arrow((-1.4, 1.1), (-1.15, 1.1), color="muted", width=0.7)
    c.arrow((0.35, 1.1), (1.2, 1.1), color="muted", width=0.7)
    c.text((0, 2.1), "helix to chromosome", pos="above", size="footnotesize")

    # one region open and read, loosely spaced beads
    for i in range(3):
        bead(c, (-1.9 + i * 0.55, -1.0), 0.24)
    c.text((-1.4, -1.7), "read", pos="below", color=READ)

    # another region packed and shut, with a Barr body at the edge
    for rr in range(3):
        for cc in range(3):
            bead(c, (1.0 + cc * 0.45, -0.7 - rr * 0.42), 0.22)
    c.text((1.5, -2.1), "shut", pos="below", color=SHUT)
    c.polygon(np.stack([-2.3 + 0.3 * np.cos(np.linspace(0, 2 * np.pi, 20)),
                        -1.9 + 0.24 * np.sin(np.linspace(0, 2 * np.pi, 20))], axis=1),
              fill=SHUT, color=SHUT, width=0.8)
    c.text((-2.3, -2.3), "Barr body", pos="below", color="muted", size="footnotesize")

    # one pore enlarged: a zoom bubble showing it sorting small from large
    a = np.radians(305)
    c.segment((R * np.cos(a), R * np.sin(a)), (4.0, -2.3), color="muted", width=0.5, dash="dashed")
    c.circle((4.4, -1.2), 1.15, fill="white", color="muted", width=1.0)
    for y in (-0.7, -1.7):
        c.segment((3.5, y), (4.05, y), color=SKIN, width=2.0)
        c.segment((4.75, y), (5.3, y), color=SKIN, width=2.0)
    c.arrow((4.1, -0.3), (4.1, -2.1), color="ink", width=0.8)
    c.circle((4.1, -0.3), 0.12, fill=tint("water", 0.4), color="water", width=0.7)
    c.circle((4.7, -0.5), 0.26, fill=tint("muted", 0.4), color="muted", width=0.8)
    c.spline([(4.95, -0.5), (5.1, -1.2), (4.9, -1.9)], color=CARRIER, width=1.6)
    c.text((4.4, -2.5), "small free, large carried", pos="below", size="footnotesize")
