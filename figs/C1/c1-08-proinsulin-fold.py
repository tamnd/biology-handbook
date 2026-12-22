"""C1, Chapter 8, fig:proinsulin-fold. On the left, the single proinsulin chain with its parts marked along it: the
B part, the C part in the middle and the A part, with the cut signal piece leaving. On the right, the same chain
folded, held by three disulfide bonds (two between A and B, one inside A), with a chaperone cradling it. A side note
shows that a wrong fold is turned back by the quality check. A drawing of our own, not to scale.

The counts come from a standard cell-biology text (alberts2023): proinsulin is about 86 residues, the A part 21 and
the B part 30, locked by three disulfide bonds."""

import numpy as np

from bhb.figlib import WIDE, bio, figure, tint

from _c1_08 import CARGO, TAG

CODE = "C1"

PROINSULIN_RES = 86     # proinsulin is about 86 residues (alberts2023)
A_RES = 21              # the A part, 21 residues
B_RES = 30              # the B part, 30 residues
BONDS = 3               # three disulfide bonds

BOND = "wall"           # a disulfide bond, drawn as a short olive-brown bar


def part(c, pts, k, label):
    """One part of the chain: a run of the cargo colour at tint k, with its name below the middle."""
    pts = np.asarray(pts, float)
    c.polyline(pts, color=CARGO, width=2.0)
    mid = pts[len(pts) // 2]
    c.label(mid + (0, 0.5), label, pos="above", color=CARGO, math=False)


@figure("c1-08-proinsulin-fold", size=(WIDE, 2.4),
        alt="Left: a straight chain with three marked parts, B then C then A, and the cut-off signal piece shown "
            "leaving. Right: the same chain folded so that the A and B parts lie together, held by three cross-links, "
            "two between A and B and one inside A. The C part loops out to one side.")
def proinsulin_fold(c):
    assert PROINSULIN_RES == 86 and A_RES == 21 and B_RES == 30 and BONDS == 3
    assert A_RES + B_RES < PROINSULIN_RES

    # the signal piece, already cut, leaving at the left
    c.segment((-6.2, 1.9), (-5.4, 1.5), color=TAG, width=1.8)
    c.arrow((-6.0, 2.1), (-6.8, 2.5), color=TAG, width=0.8)
    c.label((-6.8, 2.5), "signal piece", pos="above", color=TAG, math=False)

    # the open chain: B, then C, then A
    x = np.linspace(-5.4, -1.2, 60)
    y = 1.3 + 0.0 * x
    part(c, np.stack([x[:22], y[:22] + 0.1 * np.sin(6 * x[:22])], axis=1), 0.2, "B")
    part(c, np.stack([x[20:40], y[20:40] + 0.3 * np.sin(5 * x[20:40])], axis=1), 0.5, "C")
    part(c, np.stack([x[38:], y[38:] + 0.1 * np.sin(6 * x[38:])], axis=1), 0.3, "A")
    c.text((-3.3, -0.1), "one chain, about 86 residues", pos="below")

    # the folded chain on the right: A and B side by side, C looping out, three disulfide bonds
    bpath = [(2.0, 2.0), (2.2, 0.8), (2.4, 0.0), (2.6, 1.0)]
    apath = [(3.6, 1.9), (3.4, 0.9), (3.5, 0.1)]
    c.polyline(bpath, color=CARGO, width=2.2)
    c.polyline(apath, color=CARGO, width=2.2)
    cloop = [(2.6, 1.0), (3.0, 2.6), (3.6, 1.9)]
    c.spline(cloop, color=CARGO, width=1.6)
    c.label((2.3, 2.2), "B", pos="above", color=CARGO, math=False)
    c.label((3.7, 2.1), "A", pos="above", color=CARGO, math=False)
    c.label((3.05, 2.75), "C", pos="above", color=CARGO, math=False)

    for p, q in (((2.6, 1.3), (3.45, 1.3)), ((2.45, 0.3), (3.5, 0.3)), ((3.42, 1.4), (3.5, 0.6))):
        c.segment(p, q, color=BOND, width=2.4)
    c.label((4.4, 0.9), "three disulfide bonds", pos="right", color=BOND, math=False)

    # the chaperone cradling the fold
    c.arc((2.9, 0.9), 2.0, 200, 340, color="mutedtext", width=1.4)
    c.label((2.9, -1.2), "chaperone", pos="below", color="mutedtext", math=False)

    # a side note: the quality check turns a wrong fold back
    knot = [(-5.3, -1.0), (-4.7, -0.7), (-5.1, -1.5), (-4.6, -1.8), (-5.4, -1.9), (-5.6, -1.3)]
    c.polygon(knot, fill=tint(CARGO, 0.55), color=CARGO, width=0.8)
    c.segment((-5.5, -0.8), (-4.6, -1.9), color="ink", width=1.0)
    c.segment((-4.6, -0.8), (-5.5, -1.9), color="ink", width=1.0)
    c.text((-5.1, -2.1), "a wrong fold, turned back", pos="below")

    bio.not_to_scale(c, (6.8, -1.0), pos="left")
