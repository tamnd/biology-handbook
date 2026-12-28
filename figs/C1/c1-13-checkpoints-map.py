"""C1, Chapter 13, fig:checkpoints-map. The cell-cycle clock of fig:cell-cycle-clock with three gates on the loop,
drawn in the rust-red accent because the gates are the point of this figure. A gate near the end of G1, one at the end
of G2, and one inside M between metaphase and anaphase. Each gate holds the loop until its condition is met. A drawing
of our own, schematic, not to scale."""

from _c1_kit import inches, lines
from bhb.figlib import figure
from _c1_13 import FOLLOW, PHASE, gate, phase_arcs, polar, ring_wedge


CODE = "C1"


@figure("c1-13-checkpoints-map", size=(4.0, 3.05),
        alt="The cell cycle clock from section 2, with three gates drawn on the loop. A gate near the end of G1"
            " is labelled G1 checkpoint, is it large enough and is the DNA sound. A gate at the end of G2 is"
            " labelled G2 checkpoint, is all the DNA copied and undamaged. A gate inside M, between metaphase and"
            " anaphase, is labelled spindle checkpoint, is every chromosome gripped from both sides. Each gate has"
            " a stop sign.")
def checkpoints_map(c):
    inches(c, 4.0, 3.05)
    m, r0, r1 = (1.95, 1.28), 0.5, 0.88
    for name, low, high, mid in phase_arcs():
        ring_wedge(c, m, r0, r1, low, high, PHASE[name])
        p = polar(m, 0.69 if name != "M" else 0.38, mid)
        c.text(p, name, pos="center", color=FOLLOW if name == "M" else "ink")
    # The angle of each gate on the ring, the radius of its sign, and its words.
    for a, r, x, y, side, name, words in (
            (-68, 1.02, 2.55, 0.32, "right", "G1 checkpoint", r"big enough,\\DNA sound"),
            (105, 1.02, 1.38, 2.52, "left", "G2 checkpoint", r"all DNA copied,\\undamaged"),
            (96, 1.28, 2.05, 2.72, "right", "spindle checkpoint", r"every chromosome\\gripped")):
        c.segment(polar(m, r0 - 0.03, a), polar(m, r, a), color=FOLLOW, width=1.8)
        gate(c, polar(m, r, a))
        align = "left" if side == "right" else "right"
        c.text((x, y + 0.02), name, pos=side, color=FOLLOW, gap=0)
        lines(c, (x, y - 0.26), words, pos=side, align=align, gap=0)
