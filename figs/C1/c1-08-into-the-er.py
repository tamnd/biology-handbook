"""C1, Chapter 8, fig:into-the-er. The four steps of mech:into-the-er: a new protein threads into the endoplasmic
reticulum. The signal piece (the address) is in the tag colour; the growing chain is the cargo. The panels are
lettered to match the four numbered steps of the text. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_08 import CARGO, ER, MEMBRANE, RIBO, TAG

CODE = "C1"

PANELS = 4

CARRIER = "mutedtext"      # the guide particle that grips the signal piece, a neutral grey


def ribosome(c, at, s=1.0):
    """A ribosome: a large lower lobe and a smaller upper lobe, with a groove where the chain comes out."""
    at = np.asarray(at, float)
    c.circle(at, 0.9 * s, fill=tint(RIBO, 0.45), color=RIBO, width=0.7)
    c.circle(at + (0, 1.1 * s), 0.62 * s, fill=tint(RIBO, 0.25), color=RIBO, width=0.7)


def membrane(c, y=-1.1, x0=-3.0, x1=3.0, gap=None):
    """The endoplasmic-reticulum membrane as a band, with the lumen below. gap=(a, b) leaves a channel open."""
    c.polygon([(x0, y), (x1, y), (x1, y - 0.42), (x0, y - 0.42)], fill=tint(MEMBRANE, 0.4), color=MEMBRANE, width=0.6)
    if gap:
        c.polygon([(gap[0], y + 0.02), (gap[1], y + 0.02), (gap[1], y - 0.44), (gap[0], y - 0.44)],
                  fill="white", color=None)
        for x in gap:
            c.segment((x, y), (x, y - 0.42), color=MEMBRANE, width=0.8)


@figure("c1-08-into-the-er", size=(FULL, 2.3), panels=4,
        alt="Four panels. One: a ribosome on a messenger with a short lead piece on the new chain. Two: a carrier "
            "holds the lead piece and docks the ribosome on the membrane. Three: the chain feeds through a channel "
            "into the inside space. Four: a scissors enzyme cuts the lead piece, and the folded chain floats inside, "
            "labelled proinsulin.")
def into_the_er(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(-2.8, 2.8, -2.9, 2.9)

    # 1. the ribosome begins the chain; the first part out is the signal piece
    ribosome(p1, (0, 0.9))
    p1.segment((-2.3, -0.3), (2.3, -0.3), color=ER, width=1.0)                 # the messenger
    p1.polyline([(0.5, 1.2), (0.9, 0.6), (1.1, 0.0)], color=CARGO, width=1.3)
    p1.segment((1.1, 0.0), (1.5, -0.5), color=TAG, width=1.8)
    p1.label((1.5, -0.8), "signal", pos="below", color=TAG, math=False)
    p1.caption = "the chain starts"

    # 2. a carrier grips the signal piece and brings the ribosome to the membrane
    ribosome(p2, (-0.3, 1.4))
    membrane(p2, x0=-2.6, x1=2.6)
    p2.polyline([(0.1, 1.7), (0.5, 1.1), (0.8, 0.5)], color=CARGO, width=1.3)
    p2.circle((1.0, 0.2), 0.5, fill=tint(CARRIER, 0.4), color=CARRIER, width=0.7)
    p2.segment((0.8, 0.5), (1.0, 0.2), color=TAG, width=1.8)
    p2.label((1.0, -0.6), "carrier", pos="below", color="ink", math=False)
    p2.caption = "a carrier docks"

    # 3. the chain threads through the channel into the lumen
    ribosome(p3, (0, 1.4))
    membrane(p3, x0=-2.6, x1=2.6, gap=(-0.35, 0.35))
    p3.polyline([(0, 1.7), (0, 0.7), (-0.1, -0.3), (0.15, -1.3), (-0.1, -2.0)], color=CARGO, width=1.3)
    p3.label((0, -2.5), "lumen", pos="below", color=ER, math=False)
    p3.caption = "feeds into the ER"

    # 4. the signal piece is cut off; proinsulin is sealed inside, the ribosome leaves
    membrane(p4, x0=-2.6, x1=2.6)
    p4.circle((-1.6, 1.7), 0.6, fill=tint(RIBO, 0.3), color=RIBO, width=0.6)
    p4.arrow((-1.0, 2.0), (-0.1, 2.4), color="ink", width=0.8)
    p4.segment((-0.5, -0.95), (0.3, -0.75), color=TAG, width=1.8)             # the cut signal piece in the membrane
    blob = [(0.0, -1.4), (0.6, -1.2), (0.8, -1.8), (0.3, -2.3), (-0.3, -2.1), (-0.5, -1.6)]
    p4.polygon(blob, fill=tint(CARGO, 0.25), color=CARGO, width=0.9)
    p4.label((0.15, -1.8), "proinsulin", pos="center", color=CARGO, math=False)
    p4.caption = "signal piece cut"
