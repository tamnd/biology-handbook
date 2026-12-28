"""C1, Chapter 8, fig:proinsulin-fold. On the left, the single proinsulin chain with its parts marked along it: the
B part, the C part in the middle and the A part, with the cut signal piece leaving. On the right, the same chain
folded, held by three disulfide bonds (two between A and B, one inside A), with a chaperone cradling it. A side note
shows that a wrong fold is turned back by the quality check. A drawing of our own, not to scale.

The counts come from a standard cell-biology text (alberts2023): proinsulin is about 86 residues, the A part 21 and
the B part 30, locked by three disulfide bonds."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import CARGO, TAG, flow_arrow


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


@figure("c1-08-proinsulin-fold", size=(4.5, 2.1),
        alt="Left: a straight chain with three marked parts, B then C then A, and the cut-off signal piece shown "
            "leaving. Right: the same chain folded so that the A and B parts lie together, held by three cross-links, "
            "two between A and B and one inside A. The C part loops out to one side.")
def proinsulin_fold(c):
    inches(c, 4.5, 2.1)
    tone = {"B": 0.0, "C": 0.6, "A": 0.3}

    def strand(line, part, width=3.0):
        c.polyline(line, color=tint(CARGO, tone[part]) if tone[part] else CARGO, width=width)
    # The open chain: the signal piece is cut off at the left; then B, C and A.
    y = 1.2
    for part, a, b in (("B", 0.42, 0.98), ("C", 0.98, 1.56), ("A", 1.56, 1.95)):
        x = np.linspace(a, b, 40)
        strand(np.stack([x, y + 0.045 * np.sin(18 * x)], axis=1), part)
        c.text(((a + b) / 2, y + 0.1), part, pos="above", color=CARGO)
    c.segment((0.3, 1.28), (0.08, 1.42), color=TAG, width=3.0)
    c.arrow((0.1, 1.5), (0.0, 1.62), color=TAG, width=0.9)
    c.text((0.08, 1.68), "signal piece", pos="above right", color=TAG, gap=0)
    lines(c, (1.18, 0.78), r"one chain, about\\86 amino acids", pos="center")
    flow_arrow(c, [(2.1, 1.2), (2.42, 1.2)], width=1.0)
    # The folded chain: B below, C in a loop back over the top, A between.
    xb = np.linspace(2.75, 4.05, 50)
    strand(np.stack([xb, 0.52 + 0.03 * np.sin(12 * xb)], axis=1), "B")
    xa = np.linspace(2.88, 3.95, 50)
    ya = 0.98 + 0.03 * np.sin(12 * xa)
    end = (xb[-1], 0.52 + 0.03 * np.sin(12 * xb[-1]))
    loop = shape.spline(np.array([end, (4.25, 0.75), (4.22, 1.25), (3.75, 1.56), (3.1, 1.52), (2.72, 1.25), (2.75, 1.02), (xa[0], ya[0])]))
    strand(loop, "C")
    strand(np.stack([xa, ya], axis=1), "A")
    strand(np.stack([xb, 0.52 + 0.03 * np.sin(12 * xb)], axis=1), "B")

    def at(x, base):
        return x, base + 0.03 * np.sin(12 * x)
    for x in (3.12, 3.78):
        c.segment(at(x, 0.545), at(x, 0.955), color=BOND, width=2.4)
    c.path([at(3.24, 1.0), (3.24, 1.14), (3.5, 1.14), at(3.5, 1.0)], color=BOND, width=2.4)
    c.text((2.68, 0.52), "B", pos="left", color=CARGO, gap=1.0)
    c.text((4.02, 0.98), "A", pos="right", color=CARGO, gap=0.5)
    c.text((3.45, 1.6), "C", pos="above", color=CARGO, gap=1.5)
    c.text((3.45, 0.32), "three disulfide bonds", pos="below", color=BOND, gap=0)
