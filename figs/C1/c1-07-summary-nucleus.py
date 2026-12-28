"""C1, Chapter 7, fig:summary-nucleus (summary.md). One picture of the whole chapter: a cutaway nucleus walled by the
double envelope with pores, one pore enlarged to show it sorting small from large; inside, the packing from bare helix
through beads on a string to a folded chromosome; one region open and read, another packed and shut, with a small Barr
body at the edge. Banner: same book, read in part. Reuses the colours and signs of the chapter, not to scale."""

import numpy as np

from _c1_kit import inches, lines, rod
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import CARRIER, DNA, HISTONE, READ, SHUT, SKIN, bead, helix


CODE = "C1"
R = 3.0


@figure("c1-07-summary-nucleus", size=(5.0, 3.25),
        alt="A cutaway nucleus walled by the double envelope with pores. One pore is enlarged to show it letting a "
            "small ball through and a large ball only with a carrier. Inside, a strip runs from a bare helix through "
            "beads on a string to a folded chromosome. One region is open and marked read, another packed dark and "
            "marked shut, with a small Barr body at the edge. A banner reads same book, read in part.")
def summary_nucleus(c):
    inches(c, 5.0, 3.25)
    c.rounded_rect(0.95, 2.83, 3.95, 3.11, 0.08, fill=tint(READ, 0.85), color=READ, width=1.0)
    c.text((2.45, 2.97), "same book, read in part", pos="center", color=READ)
    # The envelope: two membranes, cut open at each pore.
    at, r0, r1 = np.array([1.75, 1.33]), 1.2, 1.32
    pores = (18, 62, 118, 162, 206, 250, 292, 338)
    half = 3.6

    def ring(r, d):
        d = np.radians(d)
        return np.stack([at[0] + r * np.cos(d), at[1] + r * np.sin(d)], axis=1)
    for a, b in zip(pores, pores[1:] + (pores[0] + 360,)):
        d = np.linspace(a + half, b - half, 40)
        c.polygon(np.vstack([ring(r1, d), ring(r0, d[::-1])]), fill=tint(SKIN, 0.86), color=SKIN, width=1.4)
    for p in pores:
        for s in (-1, 1):
            c.polyline(np.vstack([ring(r0 - 0.03, np.array([p + s * 2.7])), ring(r1 + 0.03, np.array([p + s * 2.7]))]),
                       color=HISTONE, width=2.6)
    # The packing: helix, beads on a string, chromosome.
    y = 1.98
    helix(c, (0.98, y), (1.44, y), turns=3, amp=0.045)
    c.arrow((1.49, y), (1.62, y), color="muted", width=0.7)
    c.spline([(1.66, y - 0.03), (1.76, y + 0.03), (1.95, y - 0.03), (2.14, y + 0.03), (2.23, y - 0.03)], color=DNA, width=1.0)
    for k in range(3):
        bead(c, (1.76 + 0.19 * k, y + (0.03 if k % 2 == 0 else -0.03)), 0.07, 15 * (-1) ** k)
    c.arrow((2.26, y), (2.39, y), color="muted", width=0.7)
    rod(c, (2.52, y), 0.46, 0.15, 0.4, [(0.1, 0.2), (0.5, 0.62), (0.74, 0.84)], width=0.9)
    c.text((1.7, y - 0.27), "helix to chromosome", pos="center")
    # Open and read, packed and shut.
    y = 1.12
    c.spline([(0.66, y), (0.84, y + 0.06), (1.14, y - 0.06), (1.42, y + 0.06), (1.62, y)], color=DNA, width=1.0)
    for x, h in ((0.84, 0.05), (1.14, -0.05), (1.42, 0.05)):
        bead(c, (x, y + h), 0.08, 90)
    c.text((1.14, y - 0.27), "read", pos="center", color=READ)
    for row in range(3):
        for k in range(4):
            bead(c, (2.02 + 0.145 * k + 0.0725 * (row % 2), y - 0.13 + 0.125 * row), 0.072, 40 * ((k + row) % 3))
    c.text((2.28, y - 0.35), "shut", pos="center", color=SHUT)
    # The Barr body at the edge.
    d = np.radians(272)
    p = at + 1.1 * np.array([np.cos(d), np.sin(d)])
    c.polygon(shape.place(shape.blob(0.17, 0.08, rough=0.08, rs=shape.rng("barr")), p, 2), fill=DNA, color=SHUT, width=0.8)
    c.text((p[0], p[1] + 0.21), "Barr body", pos="center", color="muted")
    # One pore, enlarged.
    big, r = np.array([4.0, 1.5]), 0.72
    pore = ring(1.26, np.array([18]))[0]
    for s in (-1, 1):
        c.segment(pore + [0.05, 0.08 * s], big + r * np.array([np.cos(np.radians(180 - s * 62)), s * np.sin(np.radians(62))]),
                  color="muted", width=0.5)
    c.circle(big, r, fill="white", color="muted", width=1.0)
    for s in (-1, 1):
        t = np.radians(np.linspace(-90, 90, 20))
        end = np.stack([big[0] + s * (0.26 - 0.08 * np.cos(t)), big[1] + 0.08 * np.sin(t)], axis=1)
        line = np.vstack([[(big[0] + s * 0.71, big[1] - 0.08)], end, [(big[0] + s * 0.71, big[1] + 0.08)]])
        c.polygon(line, fill=tint(SKIN, 0.86), color=None)
        c.polyline(line, color=SKIN, width=1.6)
    c.circle((big[0] - 0.08, big[1] + 0.42), 0.035, fill=tint("water", 0.4), color="water", width=0.8)
    c.arrow((big[0] - 0.08, big[1] + 0.35), (big[0] - 0.08, big[1] - 0.45), color="ink", width=1.0)
    x = big[0] + 0.08
    c.circle((x + 0.12, big[1] + 0.38), 0.1, fill=tint("ink", 0.75), color="ink", width=0.8)
    c.rounded_rect(x + 0.21, big[1] + 0.34, x + 0.32, big[1] + 0.42, 0.02, fill=CARRIER, color=CARRIER, width=0.6)
    c.path([(x + 0.1, big[1] + 0.26), (x + 0.01, big[1] + 0.12), (x + 0.01, big[1] - 0.45)], color="ink", width=1.0, arrow="->")
    lines(c, (big[0], 0.5), r"small ones free,\\large ones carried")
