"""F2, Chapter 3, fig:summary. The chapter in one picture: two kinds of bond on one line, and the one energy rule."""

from _f2_03 import CODE, ion_ball, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f2-03-summary", size=(w(0.95), 2.9), aspect="auto",
        alt="Three panels. The left panel, ionic bond, shows a sodium plus ion next to a chlorine minus ion with a"
            " pull between them, and a small lattice below. The middle panel, covalent bond, shows two atoms with a"
            " shared pair of dots between them, and single, double and triple bonds listed. The right panel, bond"
            " energy, shows the energy diagram with an up arrow marked breaking costs energy and a down arrow of the"
            " same height marked making gives it back. A line across the bottom joins the ionic and covalent panels"
            " and is labelled one line from even sharing to full taking.")
def summary(c):
    # ---- left: ionic bond
    c.text((0.0, 1.5), "ionic bond", pos="center")
    ion_ball(c, (-0.35, 0.85), 0.16, r"\mathrm{Na}^{+}", color="ink")
    ion_ball(c, (0.4, 0.85), 0.22, r"\mathrm{Cl}^{-}", color="ink")
    c.arrow((-0.14, 0.85), (0.14, 0.85), color="ink", width=0.7, both=True)
    for i in range(2):
        for j in range(2):
            plus = (i + j) % 2 == 0
            c.circle((i * 0.34 - 0.17, j * 0.34 + 0.0), 0.08 if plus else 0.11, color="ink", width=0.6,
                     fill=tint("ink", 0.8))

    # ---- middle: covalent bond
    c.text((3.0, 1.5), "covalent bond", pos="center")
    c.circle((2.7, 0.85), 0.16, color="ink", width=0.8)
    c.circle((3.3, 0.85), 0.16, color="ink", width=0.8)
    c.point((2.95, 0.85), r=1.3)
    c.point((3.05, 0.85), r=1.3)
    c.text((3.0, 0.3), "single, double, triple", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.0, 0.03), "shared pairs", pos="center", size="footnotesize", color="mutedtext")

    # ---- right: bond energy
    c.text((5.9, 1.5), "bond energy", pos="center")
    low, high = 0.3, 1.15
    c.path([(5.35, low), (6.0, low)], color="muted", width=0.6)
    c.path([(5.35, high), (6.0, high)], color="muted", width=0.6)
    c.arrow((6.2, low), (6.2, high), color="accent", width=0.9)
    c.text((6.35, 0.95), "breaking costs", pos="right", size="footnotesize", color="accent")
    c.arrow((6.9, high), (6.9, low), color="ink", width=0.9)
    c.text((7.05, 0.5), "making gives back", pos="right", size="footnotesize", color="mutedtext")

    # ---- the line that joins the two kinds of bond
    c.arrow((-0.7, -0.75), (3.8, -0.75), color="muted", width=0.8, both=True)
    c.text((1.55, -1.05), "one line: from even sharing to full taking", pos="center", size="footnotesize",
           color="mutedtext")
