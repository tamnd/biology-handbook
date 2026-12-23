"""G1, Chapter 12, fig:g1-12-inversion-loop-strip (03-a-piece-turned-around.md). Why a paracentric inversion hides its
recombinants, in three steps: the two chromosomes pair by looping the reversed stretch, a crossover falls inside the
loop, and the products are one chromosome with two centromeres that breaks and one with none that is lost. The panels
match mech:g1-12-inversion-loop. Our own drawing, not to scale."""

import numpy as np

from bhb.figlib import figure

from _g1_12 import centromere, tick

CODE = "G1"

PANELS = 3           # one panel for each step of mech:g1-12-inversion-loop


def paired_loop(c):
    """Two chromosomes paired as a loop: left arms, a ring in the middle, and right arms, one pair just inside the
    other so the two can be told apart."""
    for dy in (0.0, 0.22):
        c.segment((1.0, 3.0 + dy), (3.6, 3.0 + dy), color="ink", width=1.2)
        c.segment((6.4, 3.0 + dy), (9.0, 3.0 + dy), color="ink", width=1.2)
    c.circle((5.0, 3.1), 1.05, color="ink", width=1.2)
    c.circle((5.0, 3.1), 0.78, color="ink", width=1.2)
    centromere(c, 2.0, 3.0)
    centromere(c, 2.0, 3.22)


@figure("g1-12-inversion-loop-strip", size=(5.29, 2.1), panels=3, cols=3,
        alt="Three panels following a paracentric inversion heterozygote in meiosis. Panel 1: two chromosomes pair by "
            "swinging the inverted stretch into a matching loop, drawn as a ring in the middle with a centromere dot "
            "on each left arm. Panel 2: the same loop with a small cross mark inside it, a crossover within the "
            "inverted stretch. Panel 3: two crossover products, one long bar carrying two centromere dots with a "
            "jagged break across the middle labelled breaks, and one short bar with no centromere dot drifting away "
            "labelled lost.")
def inversion_loop_strip(p1, p2, p3):
    # panel 1: pair by a loop
    paired_loop(p1)
    p1.caption = "pair as a loop"
    # panel 2: a crossover falls inside the loop
    paired_loop(p2)
    tick(p2, 5.0, 4.15, ok=False, s=0.3)       # crossover inside the loop
    p2.caption = "crossover inside"
    # panel 3: a two-centromere chromosome breaks, a no-centromere piece is lost
    c = p3
    c.segment((0.8, 4.0), (9.2, 4.0), color="ink", width=1.3)
    centromere(c, 2.6, 4.0)
    centromere(c, 7.4, 4.0)
    jag = np.array([(4.6, 4.5), (4.9, 3.9), (5.1, 4.5), (5.4, 3.9), (5.6, 4.5)])
    c.path(jag, color="accent", width=1.3)
    c.label((5.0, 3.1), "breaks", pos="below", color="accent", math=False)
    c.segment((2.2, 1.5), (5.0, 1.5), color="ink", width=1.3)   # acentric piece, no dot
    c.arrow((5.4, 1.5), (7.6, 1.2), color="muted", width=1.1)
    c.label((6.8, 1.0), "lost", pos="below", color="muted", math=False)
    c.caption = "one breaks, one is lost"
