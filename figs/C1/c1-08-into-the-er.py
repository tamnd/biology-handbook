"""C1, Chapter 8, fig:into-the-er. The four steps of mech:into-the-er: a new protein threads into the endoplasmic
reticulum. The signal piece (the address) is in the tag colour; the growing chain is the cargo. The panels are
lettered to match the four numbered steps of the text. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import CARGO, ER, MEMBRANE, RIBO, TAG, big_ribosome, flow_arrow, lead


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


@figure("c1-08-into-the-er", size=(5.3, 2.6), alt="Four panels. One: a ribosome on a messenger with a short lead piece on the new chain. Two: a carrier "
            "holds the lead piece and docks the ribosome on the membrane. Three: the chain feeds through a channel "
            "into the inside space. Four: a scissors enzyme cuts the lead piece, and the folded chain floats inside, "
            "labelled proinsulin.")
def into_the_er(c):
    inches(c, 5.3, 2.6)
    top, foot = 1.02, 0.93
    c.polygon([(0, foot), (5.18, foot), (5.18, 0.42), (0, 0.42)], fill=tint(ER, 0.85), color=None)
    gate = 3.24
    for a, b in ((0, gate - 0.06), (gate + 0.06, 5.18)):
        for y in (top, foot):
            c.segment((a, y), (b, y), color=ER, width=1.4)
    for s in (-1, 1):
        c.polygon(shape.place(shape.capsule(0.2, 0.09), (gate + s * 0.09, (top + foot) / 2), 90), fill=tint("ink", 0.6),
                  color="ink", width=0.7)

    def strand(x, y, left=0.42, right=0.42):
        c.segment((x - left, y), (x + right, y), color=RIBO, width=1.2)
    # 1. The first part of the chain is the signal piece.
    x, y = 0.6, 1.85
    strand(x, y + 0.08)
    big_ribosome(c, (x, y), 0.2)
    c.segment((x, y - 0.1), (x, y - 0.26), color=CARGO, width=1.8)
    c.segment((x, y - 0.26), (x, y - 0.46), color=TAG, width=3.4)
    c.text((x, y - 0.48), "signal piece", pos="below", color=TAG, gap=1.0)
    # 2. A carrier binds it and brings the ribosome to the membrane.
    x, y = 1.95, 1.85
    strand(x, y + 0.08)
    big_ribosome(c, (x, y), 0.2)
    c.segment((x, y - 0.1), (x, y - 0.2), color=CARGO, width=1.8)
    c.polygon(shape.place(shape.blob(0.13, 0.1, rough=0.1, rs=shape.rng("carrier")), (x, y - 0.33)), fill=tint("ink", 0.75), color="ink",
              width=0.8)
    c.segment((x, y - 0.22), (x, y - 0.41), color=TAG, width=3.4)
    c.text((x, y - 0.46), "carrier", pos="below", gap=1.0)
    flow_arrow(c, [(x + 0.28, y - 0.25), (x + 0.5, y - 0.42), (x + 0.75, y - 0.52)], width=1.0)
    # 3. The chain runs through the channel.
    x, y = gate, 1.25
    strand(x, y + 0.08, right=0.3)
    big_ribosome(c, (x, y), 0.2)
    c.path(shape.spline(np.array([(x, y - 0.1), (x, 0.88), (x + 0.07, 0.78), (x - 0.07, 0.68), (x + 0.02, 0.58)])), color=CARGO, width=1.8)
    c.segment((x - 0.06, 0.88), (x - 0.24, 0.78), color=TAG, width=3.4)
    lead(c, (x + 0.24, 1.13), (x + 0.12, 1.03))
    c.text((x + 0.24, 1.14), "channel", pos="right", gap=1.0)
    # 4. The enzyme cuts the signal piece off; the folded chain is inside.
    x = 4.55
    c.polygon(shape.place(shape.blob(0.12, 0.1, rough=0.06, rs=shape.rng("knife")), (x - 0.36, foot - 0.08)), fill=tint("ink", 0.75),
              color="ink", width=0.8)
    c.segment((x - 0.62, 0.62), (x - 0.42, 0.56), color=TAG, width=3.4)
    lead(c, (x - 0.36, 1.2), (x - 0.36, foot - 0.02))
    lines(c, (x - 0.3, 1.2), r"enzyme that\\cuts", pos="above", gap=1.0)
    c.path(shape.spline(np.array([(x + 0.0, 0.75), (x + 0.1, 0.83), (x + 0.2, 0.74), (x + 0.08, 0.68), (x + 0.02, 0.6), (x + 0.16, 0.55),
                                  (x + 0.26, 0.63), (x + 0.3, 0.76)])), color=CARGO, width=1.8)
    c.text((0.02, 1.12), "cytosol", pos="right", color="muted", gap=0)
    c.text((0.02, 0.68), "inside of the ER", pos="right", color=ER, gap=0)
    for k, (x, words) in enumerate(((0.6, "the chain starts"), (1.95, "the carrier docks it"), (gate, "it runs inside"),
                                    (4.55, "proinsulin is free"))):
        c.text((x, 0.2), words, pos="center")
        c.text((x, 2.38), str(k + 1), pos="center", color="accent")
