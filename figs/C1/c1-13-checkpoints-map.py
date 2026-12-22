"""C1, Chapter 13, fig:checkpoints-map. The cell-cycle clock of fig:cell-cycle-clock with three gates on the loop,
drawn in the rust-red accent because the gates are the point of this figure. A gate near the end of G1, one at the end
of G2, and one inside M between metaphase and anaphase. Each gate holds the loop until its condition is met. A drawing
of our own, schematic, not to scale."""

from bhb.figlib import figure

from _c1_13 import CHROMO, FOLLOW, phase_arcs, polar, ring_wedge

CODE = "C1"

# The phases in grey and DNA blue so the accent is free for the gates.
COLR = {"G1": "muted", "S": CHROMO, "G2": "muted", "M": "mutedtext"}

# Each gate: angle on the loop, short name, condition line, radius of the stop sign on that angle, the anchor of
# the label block, and the side the text reads to. The two gates of G2 and M sit close at the top, so their stop
# signs go out at different radii and their labels split to the two sides, each with a short leader.
GATES = (
    (-75, "G1 gate", "big enough, DNA sound", 0.26, (0.70, -1.78), "right"),
    (-255, "G2 gate", "all DNA copied, undamaged", 0.23, (-1.05, 1.28), "left"),
    (-262.5, "spindle gate", "every chromosome gripped", 0.60, (0.35, 1.78), "right"),
)


def stop_sign(c, center, r):
    """A small octagon, a stop sign, in the accent."""
    pts = [polar(center, r, a) for a in range(22, 382, 45)]
    c.polygon(pts, color=FOLLOW, width=1.1, fill="white")


@figure("c1-13-checkpoints-map", size=(3.95, 3.4),
        alt="The cell cycle clock from section 2, with three gates on the loop drawn in rust red. A gate near the end "
            "of G1 is labelled G1 gate, big enough and DNA sound. A gate at the end of G2 is labelled G2 gate, all DNA "
            "copied and undamaged. A gate inside M, between metaphase and anaphase, is labelled spindle gate, every "
            "chromosome gripped. Each gate holds the loop until its condition is met.")
def checkpoints_map(c):
    center = (0, 0)
    r_in, r_out = 0.72, 1.12
    for name, low, high, mid in phase_arcs():
        ring_wedge(c, center, r_in, r_out, low, high, COLR[name], k=0.5)
        c.text(polar(center, (r_in + r_out) / 2, mid), name, pos="center", color="white", size="footnotesize")

    for deg, short, cond, sign_r, (lx, ly), pos in GATES:
        # a bar across the ring at the gate, a stop sign out on that angle, a short leader to the label block
        c.segment(polar(center, r_in - 0.08, deg), polar(center, r_out + 0.08, deg), color=FOLLOW, width=1.6)
        sign = polar(center, r_out + sign_r, deg)
        stop_sign(c, sign, 0.13)
        c.segment(sign, (lx, ly), color=FOLLOW, width=0.6, dash="dotted")
        c.text((lx, ly + 0.11), short, pos=pos, color=FOLLOW, size="footnotesize")
        c.text((lx, ly - 0.11), cond, pos=pos, color="muted", size="footnotesize")
