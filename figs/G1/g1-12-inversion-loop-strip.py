"""G1, Chapter 12, fig:g1-12-inversion-loop-strip (03-a-piece-turned-around.md). Why a paracentric inversion hides its
recombinants, in three steps: the two chromosomes pair by looping the reversed stretch, a crossover falls inside the
loop, and the products are one chromosome with two centromeres that breaks and one with none that is lost. The panels
match mech:g1-12-inversion-loop. Our own drawing, not to scale."""

import numpy as np

from bhb.figlib import figure

from _g1_12 import centromere, inversion_loop, tick


CODE = "G1"

PANELS = 3           # one panel for each step of mech:g1-12-inversion-loop

R, G = 1.25, 0.14    # the ring of the loop and half the distance of the two paired chromosomes


def paired_loop(c):
    """The normal chromosome (dark) and the inverted one (red) paired in a loop; returns the height of its middle."""
    top = inversion_loop(c, 5.0, 2.0, R, 4.0, G)
    centromere(c, 2.0, 2.0 + G, r=0.14)
    centromere(c, 2.0, 2.0 - G, r=0.14)
    return top


@figure("g1-12-inversion-loop-strip", size=(5.29, 2.1), panels=3, cols=3,
        alt="Three panels following a paracentric inversion heterozygote in meiosis. Panel 1: two chromosomes"
            " pair by swinging the inverted stretch into a matching loop, drawn as a double ring in the middle,"
            " with the inverted chromosome crossing itself at the foot of the ring, and a centromere dot on each"
            " left arm. Panel 2: the same loop with a small cross mark on the two paired chromosomes at the top"
            " of the ring, a crossover within the inverted stretch. Panel 3: two crossover products, one long"
            " bar carrying two centromere dots with a jagged break across the middle labelled breaks, and one"
            " short bar with no centromere dot drifting away labelled lost.")
def inversion_loop_strip(p1, p2, p3):
    # panel 1: pair by a loop
    paired_loop(p1)
    p1.caption = "pair as a loop"
    # panel 2: a crossover falls inside the loop, on the two paired chromosomes at the top of the ring
    top = paired_loop(p2)
    tick(p2, 5.0, top + R - G, ok=False, s=0.4)
    p2.caption = "crossover inside"
    # panel 3: a two-centromere chromosome breaks, a no-centromere piece is lost
    c = p3
    c.segment((0.8, 4.0), (4.7, 4.0), color="ink", width=1.6)
    c.segment((5.3, 4.0), (9.2, 4.0), color="ink", width=1.6)
    centromere(c, 2.6, 4.0, r=0.17)
    centromere(c, 7.4, 4.0, r=0.17)
    jag = np.array([(5.05, 4.75), (4.85, 4.3), (5.15, 3.95), (4.85, 3.6), (5.05, 3.25)])
    c.path(jag, color="accent", width=1.3)
    c.label((5.0, 3.2), "breaks", pos="below", color="accent", math=False)
    c.segment((1.4, 1.6), (4.4, 1.6), color="ink", width=1.6)   # acentric piece, no dot
    c.arrow((4.9, 1.6), (6.7, 1.6), color="muted", width=1.1)
    c.label((6.9, 1.6), "lost", pos="right", color="mutedtext", math=False)
    c.caption = "one breaks, one is lost"
